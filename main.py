import cv2
from core.controller import GestureController


if __name__ == "__main__":
    cap = cv2.VideoCapture(0)
    controller = GestureController()
    try:
        controller.run(cap)
    finally:
        controller.cleanup()
        if cap.isOpened():
            cap.release()
        cv2.destroyAllWindows()
