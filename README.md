# Xbox Game Price Checker

This project allows you to check and capture Xbox game add-on prices from multiple regions using Selenium and a simple Tkinter GUI.

## Features
- Fetches Xbox game add-on prices for many regions
- Captures screenshots of price pages
- Simple GUI for entering product codes and triggering the process

## Requirements
- Python 3.10+
- Google Chrome browser
- ChromeDriver (included in `core/`)
- See `requirements.txt` for Python dependencies

## Installation
1. Clone this repository.
2. Install dependencies:
   ```
   pip install -r requirements.txt
   ```
3. Ensure you have Google Chrome installed and the version matches the `chromedriver.exe` in `core/`.

## Usage
1. Run the application:
   ```
   python main.py
   ```
2. Enter the Xbox product code in the input box (e.g., `BPQ955FQFPH6`).
3. Click "Check Prices". Screenshots for each region will be saved in the `screenshot/` folder.

## Project Structure
- `main.py` - Entry point
- `core/capture_chrome.py` - Logic for capturing prices
- `gui/main_window.py` - GUI code
- `requirements.txt` - Python dependencies
- `screenshot/` - Output screenshots

## Notes
- If you get ChromeDriver errors, ensure the version matches your Chrome browser.
- This tool captures screenshots only; price extraction/automation is not included.

## License
See [LICENSE](LICENSE).
