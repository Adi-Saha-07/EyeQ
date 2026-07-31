# 👁️ EyeQ – Real-Time Object Detection Scanner

> A modern AI-powered real-time object detection system built with **YOLOv8**, **OpenCV**, and **Flask**, featuring a futuristic cyberpunk-inspired HUD and live browser streaming.

![Python](https://img.shields.io/badge/Python-3.10+-blue?style=for-the-badge&logo=python)
![YOLOv8](https://img.shields.io/badge/YOLOv8-Ultralytics-red?style=for-the-badge)
![OpenCV](https://img.shields.io/badge/OpenCV-Computer%20Vision-green?style=for-the-badge&logo=opencv)
![Flask](https://img.shields.io/badge/Flask-Web%20Streaming-black?style=for-the-badge&logo=flask)
![License](https://img.shields.io/badge/License-MIT-yellow?style=for-the-badge)

---

## 📖 Overview

EyeQ is an intelligent real-time object detection application that combines the power of **Ultralytics YOLOv8** with **OpenCV** to detect objects from a webcam or video source.

Unlike traditional detection demos, EyeQ features a **custom cyberpunk-themed Heads-Up Display (HUD)**, providing a futuristic visual experience while maintaining real-time performance.

The project supports both:

- 🖥️ Local desktop detection using OpenCV
- 🌐 Live browser streaming using Flask

---

## ✨ Features

- 🚀 Real-time object detection with YOLOv8
- 🎯 Accurate detection with configurable confidence threshold
- 🎨 Cyberpunk-inspired HUD with glowing bounding boxes
- 📹 Webcam and video file support
- 🌐 Live MJPEG browser streaming using Flask
- ⚙️ Easily configurable settings
- 🔄 Modular architecture for future expansion
- 🧩 Supports custom YOLO models

---

## 🛠️ Tech Stack

| Technology | Purpose |
|------------|---------|
| Python | Programming Language |
| YOLOv8 | Object Detection |
| OpenCV | Image & Video Processing |
| Flask | Web Streaming |
| NumPy | Numerical Operations |

---

# 📂 Project Structure

```text
EyeQ/
│
├── models/
│   └── yolov8n.pt
│
├── src/
│   └── web/
│       ├── templates/
│       │   └── index.html
│       ├── app.py
│       ├── config.py
│       ├── detector.py
│       ├── hud_overlay.py
│       └── video_stream.py
│
├── requirements.txt
├── README.md
├── CONTEXT.md
└── .gitignore
```

---

# ⚙️ Installation

### 1. Clone Repository

```bash
git clone https://github.com/yourusername/EyeQ.git

cd EyeQ
```

---

### 2. Create Virtual Environment

**Windows**

```bash
python -m venv venv

venv\Scripts\activate
```

**Linux / macOS**

```bash
python3 -m venv venv

source venv/bin/activate
```

---

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

### 4. Download YOLOv8 Model

If the model is not already present, Ultralytics will automatically download it during the first execution.

---

# ▶️ Usage

## Local Detection

```bash
python src/app.py
```

### Optional Arguments

```bash
# Webcam Index
python src/app.py --source 1

# Video File
python src/app.py --source video.mp4

# Custom Model
python src/app.py --model custom_model.pt

# Confidence Threshold
python src/app.py --conf 0.6
```

---

## Web Streaming

Run the Flask application:

```bash
python src/web/app.py
```

Open your browser:

```
http://127.0.0.1:5000
```

---

# 🖼️ Screenshots

Add screenshots here.

```
assets/
├── demo.png
├── dashboard.png
└── browser-stream.png
```

Example:

```markdown
![Detection Demo](assets/demo.png)
```

---

# 🔮 Future Roadmap

- [ ] DeepSORT object tracking
- [ ] Multiple camera support
- [ ] Object counting
- [ ] Zone detection
- [ ] Email & Telegram alerts
- [ ] Performance dashboard
- [ ] FPS optimization
- [ ] Docker support

---

# 🤝 Contributing

Contributions are welcome!

1. Fork the repository
2. Create your feature branch

```bash
git checkout -b feature/NewFeature
```

3. Commit your changes

```bash
git commit -m "Add new feature"
```

4. Push

```bash
git push origin feature/NewFeature
```

5. Open a Pull Request

---

# 📄 License

This project is licensed under the **MIT License**.

---

## ⭐ Support

If you found this project helpful, consider giving it a ⭐ on GitHub.

It motivates future development and helps others discover the project.
