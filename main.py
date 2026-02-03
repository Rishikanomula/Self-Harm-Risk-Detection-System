import time
import sys
from monitor import ScreenMonitor
from analyzer import ContentAnalyzer, RiskLevel
from ui import SupportUI
from notifier import EscalationManager
import os
from dotenv import load_dotenv

load_dotenv()

# CONFIGURATION
# Replace with the developer's phone number for the prototype
# MUST include country code
DEVELOPER_PHONE_NUMBER = os.getenv("DEVELOPER_PHONE_NUMBER") 

def main():
    print("Initializing Real-Time Screen Monitoring System...")
    print("Press Ctrl+C to stop.")

    monitor = ScreenMonitor()
    analyzer = ContentAnalyzer()
    ui = SupportUI()
    notifier = EscalationManager(DEVELOPER_PHONE_NUMBER)

    try:
        while True:
            # 1. Capture Screen
            # print("Capturing screen...")
            image = monitor.capture_screen()
            
            if image is not None:
                # 2. Extract Text
                # print("Extracting text...")
                text = analyzer.extract_text(image)
                
                # 3. Analyze Risk
                if text.strip():
                    risk = analyzer.analyze_risk(text)
                    
                    if risk != RiskLevel.SAFE:
                        print(f"Risk Detected: {risk}")
                        
                        # 4. Response
                        if risk == RiskLevel.LOW or risk == RiskLevel.HIGH:
                            # Show supportive UI for any risk
                            print("Triggering Support UI...")
                            ui.show_support_message()
                        
                        if risk == RiskLevel.HIGH:
                            # Escalate for High Risk
                            print("Triggering Escalation...")
                            notifier.escalate(risk)
                
            # Rate limiting - check every 5 seconds
            time.sleep(5)

    except KeyboardInterrupt:
        print("\nSystem stopped by user.")
    except Exception as e:
        print(f"\nAn error occurred: {e}")

if __name__ == "__main__":
    main()
