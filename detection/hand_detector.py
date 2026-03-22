import cv2
import mediapipe as mp
import mediapipe.tasks as mp_tasks
import mediapipe.tasks.vision.hand_landmarker as hand_landmarker
from mediapipe.tasks import BaseOptions
from mediapipe.tasks.vision import RunningMode
from mediapipe import Image
from config.settings import Settings


class HandDetector:
    def __init__(self):
        self._setup_model()
        self._detector = None

    def _setup_model(self):
        options = hand_landmarker.HandLandmarkerOptions(
            base_options=BaseOptions(model_asset_path=Settings.MODEL_PATH),
            running_mode=RunningMode.VIDEO,
            num_hands=1,
            min_hand_detection_confidence=Settings.MIN_DETECTION_CONF,
            min_hand_presence_confidence=Settings.MIN_PRESENCE_CONF,
            min_tracking_confidence=Settings.MIN_TRACKING_CONF
        )
        self._detector = hand_landmarker.HandLandmarker.create_from_options(options)

    def detect(self, frame_rgb, timestamp_ms):
        mp_image = Image(image_format=mp.ImageFormat.SRGB, data=frame_rgb)
        return self._detector.detect_for_video(mp_image, timestamp_ms)

    def cleanup(self):
        if self._detector:
            self._detector.close()
