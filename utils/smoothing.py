class PositionSmoothing:
    def __init__(self, alpha=0.2):
        self.alpha = alpha
        self._prev_x = None
        self._prev_y = None

    def update(self, target_x, target_y):
        if self._prev_x is None:
            self._prev_x = target_x
            self._prev_y = target_y
            return self._prev_x, self._prev_y

        curr_x = self._prev_x + (target_x - self._prev_x) * self.alpha
        curr_y = self._prev_y + (target_y - self._prev_y) * self.alpha
        self._prev_x, self._prev_y = curr_x, curr_y
        return curr_x, curr_y

    def reset(self):
        self._prev_x = None
        self._prev_y = None
