import time
import datetime
import threading

# Conditional import for pywhatkit (requires internet)
try:
    import pywhatkit
    PYWHATKIT_AVAILABLE = True
except Exception:
    PYWHATKIT_AVAILABLE = False
    print("Warning: pywhatkit not available (no internet?). Escalation will log to console only.")

class EscalationManager:
    def __init__(self, contact_number):
        self.contact_number = contact_number
        self.last_escalation_time = 0
        self.cooldown = 300  # 5 minutes cooldown between escalations

    def escalate(self, risk_level):
        """
        Escalates if High Risk is detected.
        Uses pywhatkit to send a WhatsApp message.
        """
        if risk_level != "HIGH":
            return

        current_time = time.time()
        if current_time - self.last_escalation_time < self.cooldown:
            print("Escalation on cooldown.")
            return

        print("!!! HIGH RISK DETECTED - INITIATING ESCALATION !!!")
        self.last_escalation_time = current_time

        # Run in a separate thread to avoid blocking
        t = threading.Thread(target=self._send_alert)
        t.start()

    def _send_alert(self):
        message = "ALERT: High-risk content detected on the monitored system. Please check on the user immediately."
        
        if not PYWHATKIT_AVAILABLE:
            print(f"[ESCALATION - CONSOLE ONLY] {message}")
            print(f"EMERGENCY CONTACT: {self.contact_number}")
            return
            
        try:
            # Note: pywhatkit requires a browser to be open for WhatsApp Web or it opens one.
            # It might fail in a purely headless environment or if not logged in.
            # For prototype: We assume the dev is logged into WhatsApp Web.
            
            # Using sendwhatmsg_instantly
            # phone_no needs to include country code, e.g., "+1234567890"
            pywhatkit.sendwhatmsg_instantly(self.contact_number, message, wait_time=15, tab_close=True)
            print("Escalation message sent successfully.")
        except Exception as e:
            print(f"Failed to send escalation message: {e}")
            # Fallback: Print to console prominently
            print("EMERGENCY CONTACT SHOULD BE CALLED: " + self.contact_number)
