import tkinter as tk
from tkinter import ttk
import threading

class SupportUI:
    def __init__(self):
        self.root = None
        self.is_showing = False

    def show_support_message(self, message=None):
        """
        trigger the UI in a thread-safe way or just launch it.
        Since Tkinter needs to run in the main thread usually, this is tricky if called from a background loop.
        For a prototype, we can spur a separate process or try to manage it here.
        A simple blocking popup might stop the monitoring, which is maybe okay for the moment of intervention.
        Let's try a non-blocking approach if possible, or a short blocking one.
        """
        if self.is_showing:
            return

        self.is_showing = True
        
        # Run in a separate thread so it doesn't block the main loop forever, 
        # BUT Tkinter must run in the main thread.
        # So we might need to rely on the main.py to handle the loop or run this in a way that
        # momentarily pauses monitoring to show the message, which is actually good (intervention).
        
        self.create_window(message)

    def create_window(self, message):
        self.root = tk.Tk()
        self.root.title("Support Alert")
        self.root.geometry("400x250")
        self.root.attributes("-topmost", True)  # Keep on top
        
        # Style
        bg_color = "#f0f8ff" # AliceBlue
        self.root.configure(bg=bg_color)

        label_title = tk.Label(self.root, text="We are here for you.", font=("Helvetica", 16, "bold"), bg=bg_color, fg="#2c3e50")
        label_title.pack(pady=20)

        default_msg = "It looks like you're going through a difficult moment.\nYou are not alone. Would you like to talk to someone?"
        msg_text = message if message else default_msg
        
        label_msg = tk.Label(self.root, text=msg_text, font=("Helvetica", 12), bg=bg_color, justify="center", wraplength=350)
        label_msg.pack(pady=10)

        btn_close = tk.Button(self.root, text="I'm okay, thanks", command=self.close_window, bg="#3498db", fg="white", font=("Helvetica", 10), padx=10, pady=5)
        btn_close.pack(pady=20)

        self.root.protocol("WM_DELETE_WINDOW", self.close_window)
        self.root.mainloop()

    def close_window(self):
        if self.root:
            self.root.destroy()
        self.is_showing = False
