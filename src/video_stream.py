import cv2
import time
import numpy as np
import config

class VideoStream:
    """
    Handles reading frames from a webcam or a video file.
    Provides graceful error handling if the source isn't available.
    """
    def __init__(self, source=0):
        self.source = source
        # Use DSHOW on Windows for faster initialization if source is integer
        if isinstance(source, int):
            self.cap = cv2.VideoCapture(source, cv2.CAP_DSHOW)
        else:
            self.cap = cv2.VideoCapture(source)
            
        self.is_opened = self.cap.isOpened()
        
        if not self.is_opened:
            print(f"[Warning] Could not open video source: {source}. Falling back to NO SIGNAL placeholder.")
            self.width, self.height = 640, 480
            self.fps = 30
        else:
            # Minimize internal buffer to reduce latency (always get the latest frame)
            self.cap.set(cv2.CAP_PROP_BUFFERSIZE, 1)
            
            self.fps = self.cap.get(cv2.CAP_PROP_FPS)
            if self.fps == 0 or self.fps != self.fps: # Handling NaN or 0
                self.fps = 30 # Default assumed FPS
                
            self.width = int(self.cap.get(cv2.CAP_PROP_FRAME_WIDTH))
            self.height = int(self.cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
            
        # Track FPS for live display
        self.prev_time = time.time()
        self.current_fps = 0.0

    def read(self):
        """
        Reads the next frame. Calculates current FPS.
        Returns: (success_boolean, frame, current_fps)
        """
        if not self.is_opened:
            frame = np.zeros((self.height, self.width, 3), dtype=np.uint8)
            cv2.putText(frame, "NO SIGNAL", (self.width//2 - 100, self.height//2), 
                        cv2.FONT_HERSHEY_SIMPLEX, 1, config.COLOR_NEON_MAGENTA, 2, cv2.LINE_AA)
            time.sleep(1.0 / self.fps)
            ret = True
        else:
            ret, frame = self.cap.read()
            
            if not ret:
                return False, None, 0.0
            
            # Flip horizontally to correct mirror effect on webcams
            frame = cv2.flip(frame, 1)

        # Calculate live FPS
        curr_time = time.time()
        diff = curr_time - self.prev_time
        if diff > 0:
            self.current_fps = 1.0 / diff
        self.prev_time = curr_time
        
        return True, frame, self.current_fps

    def release(self):
        """Releases the video capture resource."""
        if self.is_opened:
            self.cap.release()
