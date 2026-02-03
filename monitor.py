import mss
import numpy as np
import cv2

class ScreenMonitor:
    def __init__(self):
        self.sct = mss.mss()
        # Monitor 1 (primary)
        self.monitor = self.sct.monitors[1]

    def capture_screen(self):
        """
        Captures the screen and returns it as a numpy array (BGR for OpenCV).
        """
        try:
            screenshot = self.sct.grab(self.monitor)
            # Convert to numpy array
            img = np.array(screenshot)
            # Remove alpha channel if present (BGRA -> BGR)
            if img.shape[2] == 4:
                img = cv2.cvtColor(img, cv2.COLOR_BGRA2BGR)
            return img
        except Exception as e:
            print(f"Error capturing screen: {e}")
            return None
