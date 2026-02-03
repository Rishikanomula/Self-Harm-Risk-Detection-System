try:
    import mss
    import pytesseract
    import cv2
    import PIL
    import pywhatkit
    import tkinter
    import dotenv
    print("All dependencies imported successfully.")
except ImportError as e:
    print(f"Dependency check failed: {e}")
