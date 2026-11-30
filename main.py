import cv2
import time
import mediapipe as mp
from mediapipe.tasks.python import BaseOptions
from mediapipe.tasks.python import vision

# moving to the HAND MODEL
MODEL_PATH = "hand_landmarker.task"

# The settings for the detector
options = vision.HandLandmarkerOptions(
    base_options = BaseOptions(model_asset_path=MODEL_PATH),
    running_mode = vision.RunningMode.VIDEO,
    num_hands = 2,
)

# Build the detector from the settings
detector = vision.HandLandmarker.create_from_options(options)

print("Model loaded!")

# 1. OPEN the camera
camera = cv2.VideoCapture(0)

# keeps track of time, time.time will show how long the program had been running
start_time = time.time()
last_number_of_hands_detected = -1

# 2. LOOP while the camera is open
while camera.isOpened():
    # camera.read() <- probably useless
    ok, frame = camera.read()
    if not ok:
        print("Could not read the camera")
        break

    # mirrors the image
    frame = cv2.flip(frame, 1)

    # changing order of the colors to make videos natural
    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    # add the color order to the mediapipe image
    mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb_frame)

    # keeping track of how many MS passed (how many seconds * 1000 passed) since we started the program
    #timestamp = int(time.time() - start_time) # this is in seconds
    timestamp_ms = int((time.time() - start_time) * 1000) # this is in milliseconds

    # detecting the hands
    result = detector.detect_for_video(mp_image, timestamp_ms)
    number_of_hands_detected = len(result.hand_landmarks)

    if number_of_hands_detected != last_number_of_hands_detected:
        print("Hands detected", number_of_hands_detected)
        last_number_of_hands_detected = number_of_hands_detected

    height, width = frame.shape[:2]

    for hand in result.hand_landmarks:
        for point in hand:
            x = int(point.x * width)
            y = int(point.y * height)

            cv2.rectangle(frame, (x, y), (x+5, y+5), (0, 0, 255), -1)
        # point_1 = hand[8] / to track down specific points of the hand, can help with future parts
        # x = int(point_1.x * width)
        # y = int(point_1.y * height)
        #
        # cv2.circle(frame, (x, y), 5, (0, 255, 0), -1)
    cv2.imshow("My Webcam", frame)

    # Q for quit
    # waitKey(1) waits 1 millisecond for a key press
    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

# 4. close all windows
detector.close()
camera.release()
cv2.destroyAllWindows()