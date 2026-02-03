# Real-Time Screen Monitoring System for Self-Harm Language Detection

A research-grade prototype for early detection and supportive intervention of self-harm related behavior.

## 🧠 Project Overview
This system is designed to run locally on a user's machine, monitoring screen content for text related to self-harm or suicidal ideation. Upon detection, it categorizes the risk level and acts accordingly:
- **Low/Medium Risk**: Displays a supportive, empathetic pop-up message.
- **High Risk**: Displays the support message AND escalates by sending a WhatsApp message to a predefined emergency contact (Developer's number for this prototype).

## ⚠️ Important Prerequisites
1.  **Python 3.x**: Ensure Python is installed.
2.  **Tesseract-OCR**: This project uses `pytesseract`, which requires the Tesseract OCR engine to be installed on your system.
    - **Windows**: Download and install from [UB-Mannheim/tesseract](https://github.com/UB-Mannheim/tesseract/wiki).
    - **Note**: Ensure `tesseract.exe` is in your system's PATH. If not, you may need to modify `analyzer.py` to point to the executable location (e.g., `pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'`).

## 🛠️ Setup Instructions

1.  **Install Python Dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

2.  **Configure Emergency Contact**:
    - Open `main.py`.
    - Update the `DEVELOPER_PHONE_NUMBER` variable with the desired phone number for escalation testing (Format: `+CountryCodePhoneNumber`, e.g., `+15551234567`).

3.  **Run the System**:
    ```bash
    python main.py
    ```

## 🔐 Ethical & Privacy Considerations
- **Privacy First**: This system runs entirely locally. No screen data or extracted text is sent to the cloud or stored permanently.
- **Consent**: As a prototype, it assumes user consent. In a real-world scenario, explicit, informed consent is mandatory.
- **Support, Not Diagnosis**: This tool is an automated support aid, not a replacement for professional medical diagnosis or crisis intervention.

## 🚀 Future Enhancements
- **Machine Learning**: Replace keyword matching with NLP models (e.g., BERT, RoBERTa) for better context understanding and sentiment analysis.
- **Mobile Integration**: Extend monitoring to mobile devices.
- **Encrypted Logging**: Store encrypted logs locally for therapist review (with user consent).
- **False Positive Reduction**: Implement more sophisticated context awareness to distinguish between educational content/news and personal expressions of distress.

## 📝 License
Academic Prototype - For educational and research purposes only.
