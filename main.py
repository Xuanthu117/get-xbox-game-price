import tkinter as tk
from gui.main_window import MainWindow
def main():
    root= tk.Tk()
    root.title("Xbox Game Pass Price Checker")
    app= MainWindow(root)
    root.mainloop() 
if __name__ == "__main__":
    main()
options.add_argument("--disable-gpu")  # applicable to Windows OS only
options.add_argument("start-maximized")  # open Browser in maximized mode   