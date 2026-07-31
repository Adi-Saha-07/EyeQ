import os

# Base Directories
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MODELS_DIR = os.path.join(BASE_DIR, "models")

# Model Configuration
DEFAULT_MODEL_NAME = "yolov8n.pt"
DEFAULT_MODEL_PATH = os.path.join(MODELS_DIR, DEFAULT_MODEL_NAME)
CONFIDENCE_THRESHOLD = 0.5

# Video Source Configuration
DEFAULT_CAMERA_INDEX = 0

# HUD / Cyberpunk Style Colors (BGR format for OpenCV)
COLOR_NEON_CYAN = (255, 255, 0)      # BGR for Cyan
COLOR_NEON_MAGENTA = (255, 0, 255)   # BGR for Magenta
COLOR_DARK_BG = (30, 20, 20)         # Very dark background for HUD panels
COLOR_TEXT = (250, 250, 250)         # Near white text

# Classes to filter (Empty list means show all classes)
# Reference COCO classes for YOLOv8: 0 is 'person', 2 is 'car', etc.
FILTER_CLASSES = [] 
