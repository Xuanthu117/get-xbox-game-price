import tkinter as tk
from core.capture_chrome import CapturePrice

class MainWindow:
    def __init__(self, master):
        self.master = master
        self.create_widgets()

    def create_widgets(self):
        self.label = tk.Label(self.master, text="Welcome to Xbox Game Pass Price Checker")
        self.label.pack(pady=10)

        self.check_button = tk.Button(self.master, text="Check Prices", command=self.check_prices)
        self.check_button.pack(pady=5)

        self.quit_button = tk.Button(self.master, text="Quit", command=self.master.quit)
        self.quit_button.pack(pady=5)
        self.input_text = tk.Text(self.master, height=2, width=20, bg="light yellow")
        self.input_text.insert(tk.END, "BPQ955FQFPH6")
        self.input_text.pack(pady=5)

    def check_prices(self):
        # Placeholder for price checking logic
        print("Checking prices...", self.input_text.get("1.0", tk.END).strip())
        CapturePrice().check_prices(self.input_text.get("1.0", tk.END).strip())
    def on_click(self):
        print("Button clicked!")
        