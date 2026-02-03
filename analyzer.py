import pytesseract
import cv2
import string

# Set the path to the Tesseract executable
pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'

class RiskLevel:
    SAFE = "SAFE"
    LOW = "LOW"
    HIGH = "HIGH"

class ContentAnalyzer:
    def __init__(self):
        self.high_risk_keywords = [
            "suicide", "kill myself", "end my life", "self harm", 
            "cut myself", "i want to die", "commit suicide", "bad thoughts", "kill"
        ]
        self.low_risk_keywords = [
            "hopeless", "sadness", "depressed", "worthless", 
            "no way out", "pain", "lonely", "darkness", "sad"
        ]

    def extract_text(self, image):
        """
        Extracts text from the given image using OCR.
        Preprocesses the image (grayscale) to improve accuracy.
        """
        try:
            gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
            # Basic thresholding might help, but let's stick to raw gray first or standard Preprocessing
            # text = pytesseract.image_to_string(gray)
            # Using --psm 6 or 3 can sometimes be better for blocks of text
            text = pytesseract.image_to_string(gray)
            return text
        except Exception as e:
            print(f"Error during OCR: {e}")
            return ""

    def analyze_risk(self, text):
        """
        Analyzes the text for risk keywords.
        Returns the highest calculated risk Level.
        """
        if not text:
            return RiskLevel.SAFE

        # Normalize text: lowercase and remove punctuation
        text_lower = text.lower()
        # We want to match phrases, so we can't just strip all punctuation blindly if it breaks phrases,
        # but for simplicity let's check substring presence or simple regex.
        # Simple substring check is robust enough for a prototype.
        
        # Check High Risk
        for phrase in self.high_risk_keywords:
            if phrase in text_lower:
                print(f"Detected High Risk Phrase: {phrase}")
                return RiskLevel.HIGH

        # Check Low Risk
        for phrase in self.low_risk_keywords:
            if phrase in text_lower:
                print(f"Detected Low Risk Keyword: {phrase}")
                return RiskLevel.LOW

        return RiskLevel.SAFE
