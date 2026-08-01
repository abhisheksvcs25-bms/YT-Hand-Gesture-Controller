import cv2
import mediapipe as mp


class HandDetector:

    def __init__(self):
        self.mpHands = mp.solutions.hands

        self.hands = self.mpHands.Hands(
            static_image_mode=False,
            max_num_hands=1,
            min_detection_confidence=0.7,
            min_tracking_confidence=0.7
        )

        self.mpDraw = mp.solutions.drawing_utils
        self.results = None

    def find_hands(self, frame, draw=True):

        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

        self.results = self.hands.process(rgb)

        if self.results.multi_hand_landmarks:

            for hand_landmarks in self.results.multi_hand_landmarks:

                if draw:
                    self.mpDraw.draw_landmarks(
                        frame,
                        hand_landmarks,
                        self.mpHands.HAND_CONNECTIONS
                    )

        return frame

    def find_position(self, frame):

        landmark_list = []

        if self.results and self.results.multi_hand_landmarks:

            hand = self.results.multi_hand_landmarks[0]

            h, w, c = frame.shape

            for id, lm in enumerate(hand.landmark):

                cx = int(lm.x * w)
                cy = int(lm.y * h)

                landmark_list.append([id, cx, cy])

        return landmark_list

    def fingers_up(self, landmark_list):

        fingers = []

        if len(landmark_list) == 0:
            return fingers

        # Thumb
        if landmark_list[4][1] > landmark_list[3][1]:
            fingers.append(1)
        else:
            fingers.append(0)

        tips = [8, 12, 16, 20]

        # Other four fingers
        for tip in tips:
            if landmark_list[tip][2] < landmark_list[tip - 2][2]:
                fingers.append(1)
            else:
                fingers.append(0)

        return fingers