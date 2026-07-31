import cv2
from ultralytics import YOLO
import config
import os

class YOLODetector:
    """
    Wrapper for the YOLO model.
    Handles loading the weights and running inference on a frame.
    """
    def __init__(self, model_path=config.DEFAULT_MODEL_PATH, conf=config.CONFIDENCE_THRESHOLD, filter_classes=config.FILTER_CLASSES):
        self.model_path = model_path
        self.conf = conf
        self.filter_classes = filter_classes
        
        # Ensure the models directory exists
        if not os.path.exists(config.MODELS_DIR):
            os.makedirs(config.MODELS_DIR)

        print(f"[*] Loading YOLO model from {self.model_path}...")
        # If the model doesn't exist locally, Ultralytics will auto-download it (e.g., yolov8n.pt) to the current directory. 
        # We handle this by passing the explicit path.
        self.model = YOLO(self.model_path)
        print("[*] Model loaded successfully.")

    def detect(self, frame):
        """
        Runs YOLO inference on a single frame.
        Returns a list of detections: [{"box": [x1, y1, x2, y2], "class_id": id, "class_name": name, "conf": score}, ...]
        """
        # Run inference
        # If filter_classes is empty, we pass None to avoid filtering everything out
        classes_arg = self.filter_classes if len(self.filter_classes) > 0 else None
        results = self.model(frame, verbose=False, conf=self.conf, classes=classes_arg)
        
        detections = []
        for result in results:
            boxes = result.boxes
            for box in boxes:
                # Bounding box coordinates (xyxy format: top-left x, top-left y, bottom-right x, bottom-right y)
                x1, y1, x2, y2 = map(int, box.xyxy[0])
                
                # Confidence score
                conf = float(box.conf[0])
                
                # Class ID and Name
                cls_id = int(box.cls[0])
                cls_name = self.model.names[cls_id]
                
                detections.append({
                    "box": [x1, y1, x2, y2],
                    "class_id": cls_id,
                    "class_name": cls_name,
                    "conf": conf
                })
                
        return detections
