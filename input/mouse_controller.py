import pyautogui


class MouseController:
    def __init__(self):
        self._failsafe = pyautogui.FAILSAFE
        pyautogui.FAILSAFE = False

    def move_to(self, x, y):
        pyautogui.moveTo(x, y)

    def click(self):
        pyautogui.mouseDown()
        pyautogui.mouseUp()

    def close_window(self):
        pyautogui.hotkey('alt', 'f4')

    def restore_failsafe(self):
        pyautogui.FAILSAFE = self._failsafe
