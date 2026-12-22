# Real-Time Hand Detection

A small computer-vision demo that detects hands from a webcam and visualizes their landmarks. It uses MediaPipe Tasks for video-mode hand tracking and OpenCV for camera capture and display.

## What it does

- Detects up to two hands in the live camera feed.
- Mirrors the preview and draws the detected hand landmarks.
- Prints the number of detected hands when that count changes.
- Includes the `hand_landmarker.task` model file.

## Run it

Requires Python 3 and a webcam. From the repository root:

```bash
pip install opencv-python mediapipe
python main.py
```

Press `q` in the preview window to quit. The script opens the default camera (index `0`), and expects the model file to remain in the repository root.
