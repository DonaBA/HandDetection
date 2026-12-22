# Hand Detection

Real-time webcam hand detection and landmark visualization using MediaPipe Tasks and OpenCV. `main.py` processes frames from the default camera, detects up to two hands, draws their landmarks, and reports the number detected. The `hand_landmarker.task` model file is included.

## Requirements

- Python 3
- OpenCV (`opencv-python`)
- MediaPipe (`mediapipe`)
- A webcam

## Run

Install the Python packages, then run:

```bash
pip install opencv-python mediapipe
python main.py
```

Press `q` in the camera window to quit.
