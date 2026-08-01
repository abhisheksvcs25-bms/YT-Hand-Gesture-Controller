class GestureController:
    def __init__(self):
        self.previous_gesture = "NONE"

    def recognize(self, fingers):
        # Index finger only
        if fingers == [0, 1, 0, 0, 0]:
            return "DOWN"

        # Index + middle fingers
        if fingers == [0, 1, 1, 0, 0]:
            return "UP"

        return "NONE"

    def get_action(self, fingers):
        current_gesture = self.recognize(fingers)

        action = None

        # Trigger only when the gesture CHANGES
        if current_gesture != self.previous_gesture:

            if current_gesture == "DOWN":
                action = "DOWN"

            elif current_gesture == "UP":
                action = "UP"

        self.previous_gesture = current_gesture

        return action, current_gesture