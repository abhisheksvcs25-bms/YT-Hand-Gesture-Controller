import cv2
import pyautogui
import time
from hand_detector import HandDetector

cap = cv2.VideoCapture(0)

detector = HandDetector()

last_action_time = 0
cooldown = 0.8

while True:

    success, frame = cap.read()

    if not success:
        break

    frame = cv2.flip(frame, 1)

    frame = detector.find_hands(frame)

    landmarks = detector.find_position(frame)

    gesture_text = "No Hand"

    if len(landmarks) != 0:

        # Finger states
        index_up = landmarks[8][2] < landmarks[6][2]
        middle_up = landmarks[12][2] < landmarks[10][2]
        ring_up = landmarks[16][2] < landmarks[14][2]
        little_up = landmarks[20][2] < landmarks[18][2]

        current_time = time.time()

        # One finger -> Next Short
        if index_up and not middle_up and not ring_up and not little_up:

            gesture_text = "1 Finger - NEXT"

            if current_time - last_action_time > cooldown:
                pyautogui.press("down")
                last_action_time = current_time

        # Two fingers -> Previous Short
        elif index_up and middle_up and not ring_up and not little_up:

            gesture_text = "2 Fingers - PREVIOUS"

            if current_time - last_action_time > cooldown:
                pyautogui.press("up")
                last_action_time = current_time

        else:
            gesture_text = "No Action"

    cv2.putText(
        frame,
        gesture_text,
        (20, 40),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (0, 255, 0),
        2
    )

    cv2.imshow("YouTube Hand Gesture Controller", frame)

    key = cv2.waitKey(1)

    if key == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()
