import cv2
import time
import pyautogui
from detection.hand_detector import HandDetector
from gestures.gesture_handler import GestureHandler
from input.mouse_controller import MouseController
from utils.smoothing import PositionSmoothing
from config.settings import Settings


class GestureController:
    def __init__(self):
        self.settings = Settings()
        self.detector = HandDetector()
        self.gestures = GestureHandler(self.settings)
        self.mouse = MouseController()
        self.smoothing = PositionSmoothing(self.settings.SMOOTHING_ALPHA)

        self._is_grabbing = False
        self._last_close_time = 0
        self._prev_x = None
        self._prev_y = None

    def run(self, cap):
        print("Initializing camera...")
        cap.set(cv2.CAP_PROP_FRAME_WIDTH, self.settings.SCREEN_WIDTH)
        cap.set(cv2.CAP_PROP_FRAME_HEIGHT, self.settings.SCREEN_HEIGHT)

        w_screen, h_screen = pyautogui.size()
        print("Gesture Controller Active. Press 'q' to quit.")

        with self.detector._detector as detector:
            while True:
                ret, frame = cap.read()
                if not ret:
                    break

                frame = cv2.flip(frame, 1)
                frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
                timestamp_ms = int(time.time() * 1000)

                detection = detector.detect(frame_rgb, timestamp_ms)

                if detection.hand_landmarks:
                    landmarks = detection.hand_landmarks[0]
                    self._draw_feedback(frame, landmarks)

                    target_x = int(landmarks[8].x * w_screen)
                    target_y = int(landmarks[8].y * h_screen)

                    curr_x, curr_y = self.smoothing.update(target_x, target_y)
                    self.mouse.move_to(curr_x, curr_y)

                    self._handle_gestures(frame, landmarks, w_screen, h_screen)

                cv2.imshow("Gesture Controller", frame)
                if cv2.waitKey(1) & 0xFF == ord('q'):
                    break

    def _draw_feedback(self, frame, landmarks):
        w, h = frame.shape[1], frame.shape[0]
        for i, pt in enumerate([4, 8, 20]):
            color = [(0, 255, 0), (255, 0, 0), (0, 0, 255)][i]
            cv2.circle(frame, (int(landmarks[pt].x * w), int(landmarks[pt].y * h)), 10, color, -1)

    def _handle_gestures(self, frame, landmarks, w_screen, h_screen):
        if self.gestures.is_pinching(landmarks):
            if not self._is_grabbing:
                self.mouse.click()
                self._is_grabbing = True
            cv2.putText(frame, "GRABBING", (50, 50), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
        else:
            if self._is_grabbing:
                self.mouse.click()
                self._is_grabbing = False

        if self.gestures.is_closing(landmarks):
            now = time.time()
            if now - self._last_close_time > self.settings.COOLDOWN_TIME:
                self.mouse.close_window()
                self._last_close_time = now
                cv2.putText(frame, "CLOSED", (50, 100), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)

    def cleanup(self):
        if self._is_grabbing:
            self.mouse.click()
        self.detector.cleanup()
