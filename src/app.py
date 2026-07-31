import cv2
import argparse
import sys
import os
from video_stream import VideoStream
from detector import YOLODetector
import hud_overlay
import config

def parse_args():
    parser = argparse.ArgumentParser(description="EyeQ Real-Time Object Detection")
    parser.add_argument("--source", type=str, default=str(config.DEFAULT_CAMERA_INDEX), 
                        help="Video source: camera index (e.g. 0) or file path")
    parser.add_argument("--model", type=str, default=config.DEFAULT_MODEL_NAME, 
                        help="YOLO model name (e.g. yolov8n.pt)")
    parser.add_argument("--conf", type=float, default=config.CONFIDENCE_THRESHOLD, 
                        help="Confidence threshold for detections")
    return parser.parse_args()

def main():
    args = parse_args()

    # Determine if source is an integer (camera index) or a file path
    source = int(args.source) if args.source.isdigit() else args.source

    try:
        print(f"[*] Initializing video stream from source: {source}...")
        stream = VideoStream(source)
    except ValueError as e:
        print(e)
        sys.exit(1)

    print("[*] Initializing YOLO detector...")
    # Update model path if a different model name was provided
    model_path = args.model if args.model.endswith('.pt') else f"{args.model}.pt"
    if not os.path.isabs(model_path):
        model_path = os.path.join(config.MODELS_DIR, model_path)
        
    detector = YOLODetector(model_path=model_path, conf=args.conf)

    print("[*] System Ready. Press 'q' to quit.")
    
    while True:
        ret, frame, fps = stream.read()
        if not ret:
            print("[!] Failed to read frame or end of video stream.")
            break
            
        # Run inference
        detections = detector.detect(frame)
        
        # Draw HUD and Bounding Boxes
        hud_overlay.draw_detections(frame, detections)
        hud_overlay.draw_hud(frame, fps, len(detections), model_name=args.model)
        
        # Display the output
        cv2.imshow("EyeQ - Object Detection HUD", frame)
        
        # Press 'q' to exit cleanly
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break
            
    stream.release()
    cv2.destroyAllWindows()
    print("[*] Exiting gracefully.")

if __name__ == "__main__":
    main()
