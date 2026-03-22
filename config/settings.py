import os

class Settings:
    MODEL_PATH = 'hand_landmarker.task'
    MODEL_URL = "https://storage.googleapis.com/mediapipe-models/hand_landmarker/hand_landmarker/float16/1/hand_landmarker.task"
    
    SCREEN_WIDTH = 640
    SCREEN_HEIGHT = 480
    
    SMOOTHING_ALPHA = 0.2
    PINCH_THRESHOLD = 0.04
    CLOSE_THRESHOLD = 0.04
    COOLDOWN_TIME = 2.0
    
    MIN_DETECTION_CONF = 0.7
    MIN_PRESENCE_CONF = 0.7
    MIN_TRACKING_CONF = 0.7
    
    def __init__(self):
        self._load_from_env()
    
    def _load_from_env(self):
        if os.getenv('SMOOTHING'):
            self.SMOOTHING_ALPHA = float(os.getenv('SMOOTHING'))
        if os.getenv('PINCH_THRESHOLD'):
            self.PINCH_THRESHOLD = float(os.getenv('PINCH_THRESHOLD'))
        if os.getenv('CLOSE_THRESHOLD'):
            self.CLOSE_THRESHOLD = float(os.getenv('CLOSE_THRESHOLD'))
        if os.getenv('COOLDOWN_TIME'):
            self.COOLDOWN_TIME = float(os.getenv('COOLDOWN_TIME'))
