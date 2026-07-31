import os
import sys
import cv2
import time
import threading
from flask import Flask, render_template, Response, jsonify

# Add the parent directory to sys.path so we can import our core modules
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import config
from video_stream import VideoStream
from detector import YOLODetector
import hud_overlay

app = Flask(__name__)

# ─────────────────────────────────────────────
#  Shared State
# ─────────────────────────────────────────────
stream: VideoStream = None
detector: YOLODetector = None
detection_thread: threading.Thread = None

latest_frame_bytes: bytes = b''
frame_lock = threading.Lock()

stats = {
    "fps": 0.0,
    "object_count": 0,
    "model_name": config.DEFAULT_MODEL_NAME,
    "detections": []
}
stats_lock = threading.Lock()

stop_event = threading.Event()
camera_running = False
camera_lock = threading.Lock()

# Heartbeat: updated every time the browser sends /ping
last_ping_time = 0.0
PING_TIMEOUT = 3.0   # seconds — if no ping for this long, stop camera


# ─────────────────────────────────────────────
#  Detection Thread
# ─────────────────────────────────────────────

def detection_loop():
    global stream, detector, latest_frame_bytes

    print("[*] Detection thread: initializing camera and model...")
    stream = VideoStream(config.DEFAULT_CAMERA_INDEX)
    if detector is None:
        detector = YOLODetector()

    print("[*] Detection thread: running.")

    while not stop_event.is_set():
        ret, frame, fps = stream.read()
        if not ret or frame is None:
            time.sleep(0.05)
            continue

        detections = detector.detect(frame)
        hud_overlay.draw_detections(frame, detections)
        hud_overlay.draw_hud(frame, fps, len(detections))

        ret_enc, buffer = cv2.imencode('.jpg', frame, [cv2.IMWRITE_JPEG_QUALITY, 80])
        if ret_enc:
            with frame_lock:
                latest_frame_bytes = buffer.tobytes()

        det_summary = [{"class_name": d["class_name"], "conf": round(d["conf"], 2)} for d in detections]
        with stats_lock:
            stats["fps"] = round(fps, 1)
            stats["object_count"] = len(detections)
            stats["detections"] = det_summary

    # Release camera on exit
    print("[*] Detection thread: releasing camera.")
    if stream is not None:
        stream.release()
        stream = None
    with frame_lock:
        latest_frame_bytes = b''


def start_camera():
    global detection_thread, camera_running
    with camera_lock:
        if camera_running:
            return
        camera_running = True
    stop_event.clear()
    detection_thread = threading.Thread(target=detection_loop, daemon=True)
    detection_thread.start()
    print("[+] Camera STARTED.")


def stop_camera():
    global camera_running, detection_thread
    with camera_lock:
        if not camera_running:
            return
        camera_running = False
    print("[-] Camera STOPPING...")
    stop_event.set()
    if detection_thread and detection_thread.is_alive():
        detection_thread.join(timeout=5)
    detection_thread = None
    print("[-] Camera STOPPED.")


# ─────────────────────────────────────────────
#  Watchdog Thread
#  Stops the camera when no ping has arrived
#  within PING_TIMEOUT seconds.
# ─────────────────────────────────────────────

def watchdog_loop():
    global last_ping_time
    while True:
        time.sleep(1)
        with camera_lock:
            running = camera_running
        if running:
            elapsed = time.time() - last_ping_time
            if elapsed > PING_TIMEOUT:
                print(f"[!] No ping for {elapsed:.1f}s — stopping camera.")
                threading.Thread(target=stop_camera, daemon=True).start()


# ─────────────────────────────────────────────
#  MJPEG Stream Generator
# ─────────────────────────────────────────────

def generate_stream():
    while True:
        with frame_lock:
            frame = latest_frame_bytes
        if frame:
            yield (
                b'--frame\r\n'
                b'Content-Type: image/jpeg\r\n\r\n' + frame + b'\r\n'
            )
        time.sleep(1 / 30)


# ─────────────────────────────────────────────
#  Flask Routes
# ─────────────────────────────────────────────

@app.route('/')
def index():
    return render_template('index.html')


@app.route('/video_feed')
def video_feed():
    return Response(generate_stream(), mimetype='multipart/x-mixed-replace; boundary=frame')


@app.route('/ping', methods=['POST'])
def ping():
    """Browser calls this every second to signal it's still alive."""
    global last_ping_time
    last_ping_time = time.time()
    start_camera()          # no-op if already running
    return '', 204


@app.route('/stats')
def get_stats():
    with stats_lock:
        return jsonify(stats)


# ─────────────────────────────────────────────
#  Entry Point
# ─────────────────────────────────────────────

if __name__ == '__main__':
    # Start watchdog
    threading.Thread(target=watchdog_loop, daemon=True).start()

    print("[*] EyeQ Web Stream at http://127.0.0.1:5000")
    print("[*] Camera starts when browser opens the page, stops when it closes.")
    app.run(host='0.0.0.0', port=5000, debug=False, threaded=True)
