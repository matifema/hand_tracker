import math
from typing import Optional


class GestureHandler:
    def __init__(self, settings):
        self.settings = settings

    def calculate_distance(self, point1, point2):
        return math.hypot(point1.x - point2.x, point1.y - point2.y)

    def is_pinching(self, landmarks) -> bool:
        index_tip = landmarks[8]
        thumb_tip = landmarks[4]
        return self.calculate_distance(index_tip, thumb_tip) < self.settings.PINCH_THRESHOLD

    def is_closing(self, landmarks) -> bool:
        pinky_tip = landmarks[20]
        thumb_tip = landmarks[4]
        return self.calculate_distance(pinky_tip, thumb_tip) < self.settings.CLOSE_THRESHOLD
