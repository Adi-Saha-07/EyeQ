# EyeQ - Project Context

## Project Purpose
EyeQ is a real-time object detection system designed to provide a highly stylized, cyberpunk-themed Heads-Up Display (HUD) over a live video feed. It uses state-of-the-art YOLOv8 models for accurate object localization and classification.

## Current State
The project is fully functional and supports two run modes:
1. **Local GUI Mode**: Uses OpenCV `imshow` to display the annotated feed.
2. **Web Stream Mode**: Uses a Flask server to stream the feed to a browser via MJPEG over HTTP.

## Architecture Overview
- `src/config.py`: Centralized configuration. Defines colors, model paths, and detection thresholds.
- `src/video_stream.py`: Abstracts `cv2.VideoCapture` to handle frame retrieval and live FPS calculation.
- `src/detector.py`: Wraps the `ultralytics` YOLO model. Handles downloading default weights, inference, and formatting results.
- `src/hud_overlay.py`: The visual core. Handles all OpenCV drawing operations to create the cyberpunk aesthetic (corner brackets, neon colors, data panels).
- `src/app.py`: The main CLI entry point for local viewing.
- `src/web/app.py`: The Flask server for remote viewing.

## Key Design Decisions
- **YOLOv8 via `ultralytics`**: Chosen for its incredible speed and ease of use. It automatically downloads missing models and provides a very clean Python API.
- **OpenCV**: Standard for real-time video manipulation. Fast enough to handle per-frame drawing of complex HUD elements.
- **Modular Structure**: The drawing logic (`hud_overlay.py`) is completely decoupled from the detection logic (`detector.py`). This allows swapping models or changing the visual style without rewriting the core loop.

## How to Swap in a Custom-Trained Model
1. Train a model using YOLOv8 (e.g., via Roboflow or custom dataset).
2. Export the weights as a `.pt` file (e.g., `best.pt`).
3. Place `best.pt` into the `models/` directory.
4. Run the app with the `--model` flag: `python src/app.py --model best.pt`.

## Known Limitations & Future Improvements
- **Multi-Camera Support**: Currently limited to a single video source at a time.
- **Object Tracking**: Currently only does detection. Integrating DeepSORT or ByteTrack would allow assigning persistent IDs to objects.
- **Audio Alerts**: Could trigger sounds when specific classes (e.g., "person") enter restricted zones.
