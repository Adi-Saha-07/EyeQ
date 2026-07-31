# EyeQ - Real-Time Object Detection Scanner

A highly stylized, real-time object detection system powered by YOLOv8 and OpenCV, featuring a cyberpunk-themed Heads-Up Display (HUD) and web-streaming capabilities.

![EyeQ Demo Placeholder](https://via.placeholder.com/800x450.png?text=EyeQ+Demo+Screenshot)

## Features
- **Real-Time Detection**: Powered by Ultralytics YOLOv8 for blazing-fast performance.
- **Cyberpunk HUD**: Custom-styled bounding boxes, neon glowing effects, and a dynamic info panel.
- **Dual Run Modes**: Run locally in an OpenCV window, or stream over HTTP via a Flask web application.
- **Modular & Extensible**: Easily swap out the default YOLOv8n model for your own custom-trained weights.
- **Configurable**: Adjust confidence thresholds, target specific classes, and change camera sources via command-line arguments.

## Tech Stack
- **Python 3.10+**
- **Ultralytics YOLOv8** (Deep Learning / Vision)
- **OpenCV (`opencv-python`)** (Video Processing & UI)
- **Flask** (Web Streaming)
- **NumPy**

## Setup Instructions

1. **Clone or Download the Repository**
2. **Create a Virtual Environment**
   ```bash
   python -m venv venv
   # On Windows:
   venv\Scripts\activate
   # On macOS/Linux:
   source venv/bin/activate
   ```
3. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```
   *(Note: The first time you run the app, the YOLOv8 weights will be downloaded automatically.)*

## Usage

### Local OpenCV Window Mode
Run the main script to process your default webcam feed and display it in a local window.
```bash
python src/app.py
```

**Options**:
- Change source: `python src/app.py --source 1` (or path to video file: `--source path/to/video.mp4`)
- Change model: `python src/app.py --model custom_model.pt`
- Adjust threshold: `python src/app.py --conf 0.6`

### Remote Web Stream Mode
Start the Flask server to stream the processed feed to a browser.
```bash
python src/web/app.py
```
Then open `http://127.0.0.1:5000` in your web browser.

## Project Structure
```text
realtime-object-detection/
├── src/
│   ├── detector.py        # YOLO model wrapper and inference logic
│   ├── video_stream.py    # Robust webcam/video file capture
│   ├── hud_overlay.py     # Cyberpunk HUD drawing functions
│   ├── config.py          # Centralized settings and colors
│   ├── app.py             # Main CLI entry point for local viewing
│   └── web/
│       ├── app.py         # Flask server for MJPEG streaming
│       └── templates/
│           └── index.html # Cyberpunk themed web interface
├── models/                # Directory for .pt weight files
├── requirements.txt       # Project dependencies
├── CONTEXT.md             # Developer context and architecture
└── README.md              # Setup and usage guide (this file)
```

## Future Improvements
- [ ] Add DeepSORT for persistent object tracking across frames.
- [ ] Support multiple concurrent camera feeds.
- [ ] Integrate audio alerts for specific zone intrusions.

## Credits
- Built using [Ultralytics YOLO](https://github.com/ultralytics/ultralytics).
- UI elements powered by [OpenCV](https://opencv.org/).
