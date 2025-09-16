import os
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
import time
class CapturePrice:
    def __init__(self):
        pass
    def check_prices(self, productCode):
        # Define the links for different regions
        links = {
            # "US": f"https://www.xbox.com/en-US/games/browse/ProductAddOns_{productCode}",
            # "Turkey": f"https://www.xbox.com/tr-TR/games/browse/ProductAddOns_{productCode}",
            "Argentina": f"https://www.xbox.com/es-AR/games/browse/ProductAddOns_{productCode}",
            # Americas
            # "Argentina (AR)": f"https://www.xbox.com/es-AR/games/browse/ProductAddOns_{productCode}",
            # "Bolivia (BO)": f"https://www.xbox.com/es-BO/games/browse/ProductAddOns_{productCode}",
            # "Brazil (BR)": f"https://www.xbox.com/pt-BR/games/browse/ProductAddOns_{productCode}",
            # "Canada - English (CA-EN)": f"https://www.xbox.com/en-CA/games/browse/ProductAddOns_{productCode}",
            # "Canada - French (CA-FR)": f"https://www.xbox.com/fr-CA/games/browse/ProductAddOns_{productCode}",
            # "Chile (CL)": f"https://www.xbox.com/es-CL/games/browse/ProductAddOns_{productCode}",
            # "Colombia (CO)": f"https://www.xbox.com/es-CO/games/browse/ProductAddOns_{productCode}",
            # "Costa Rica (CR)": f"https://www.xbox.com/es-CR/games/browse/ProductAddOns_{productCode}",
            # "Ecuador (EC)": f"https://www.xbox.com/es-EC/games/browse/ProductAddOns_{productCode}",
            # "El Salvador (SV)": f"https://www.xbox.com/es-SV/games/browse/ProductAddOns_{productCode}",
            # "Guatemala (GT)": f"https://www.xbox.com/es-GT/games/browse/ProductAddOns_{productCode}",
            # "Honduras (HN)": f"https://www.xbox.com/es-HN/games/browse/ProductAddOns_{productCode}",
            # "Mexico (MX)": f"https://www.xbox.com/es-MX/games/browse/ProductAddOns_{productCode}",
            # "Nicaragua (NI)": f"https://www.xbox.com/es-NI/games/browse/ProductAddOns_{productCode}",
            # "Panama (PA)": f"https://www.xbox.com/es-PA/games/browse/ProductAddOns_{productCode}",
            # "Paraguay (PY)": f"https://www.xbox.com/es-PY/games/browse/ProductAddOns_{productCode}",
            # "Peru (PE)": f"https://www.xbox.com/es-PE/games/browse/ProductAddOns_{productCode}",
            # "Uruguay (UY)": f"https://www.xbox.com/es-UY/games/browse/ProductAddOns_{productCode}",

            # # Asia-Pacific
            # "Australia (AU)": f"https://www.xbox.com/en-AU/games/browse/ProductAddOns_{productCode}",
            # "Hong Kong (HK)": f"https://www.xbox.com/en-HK/games/browse/ProductAddOns_{productCode}",
            # "India (IN)": f"https://www.xbox.com/en-IN/games/browse/ProductAddOns_{productCode}",
            # "Indonesia (ID)": f"https://www.xbox.com/id-ID/games/browse/ProductAddOns_{productCode}",
            # "Malaysia (MY)": f"https://www.xbox.com/en-MY/games/browse/ProductAddOns_{productCode}",
            # "New Zealand (NZ)": f"https://www.xbox.com/en-NZ/games/browse/ProductAddOns_{productCode}",
            # "Philippines (PH)": f"https://www.xbox.com/en-PH/games/browse/ProductAddOns_{productCode}",
            # "Singapore (SG)": f"https://www.xbox.com/en-SG/games/browse/ProductAddOns_{productCode}",
            # "Vietnam (VN)": f"https://www.xbox.com/vi-VN/games/browse/ProductAddOns_{productCode}",
            # "Thailand (TH)": f"https://www.xbox.com/th-TH/games/browse/ProductAddOns_{productCode}",
            # "South Korea (KR)": f"https://www.xbox.com/ko-KR/games/browse/ProductAddOns_{productCode}",
            # "China (CN)": f"https://www.xbox.com/zh-CN/games/browse/ProductAddOns_{productCode}",
            # "Taiwan (TW)": f"https://www.xbox.com/zh-TW/games/browse/ProductAddOns_{productCode}",
            # "Japan (JP)": f"https://www.xbox.com/ja-JP/games/browse/ProductAddOns_{productCode}",

            # # Middle East & Africa
            # "Algeria (DZ)": f"https://www.xbox.com/ar-DZ/games/browse/ProductAddOns_{productCode}",
            # "Morocco (MA)": f"https://www.xbox.com/ar-MA/games/browse/ProductAddOns_{productCode}",
            # "South Africa (ZA)": f"https://www.xbox.com/en-ZA/games/browse/ProductAddOns_{productCode}",
            # "Tunisia (TN)": f"https://www.xbox.com/ar-TN/games/browse/ProductAddOns_{productCode}",
            # "Turkey (TR)": f"https://www.xbox.com/tr-TR/games/browse/ProductAddOns_{productCode}",
            # "Israel (IL)": f"https://www.xbox.com/he-IL/games/browse/ProductAddOns_{productCode}",
            # "United Arab Emirates (AE)": f"https://www.xbox.com/ar-AE/games/browse/ProductAddOns_{productCode}",
            # "Saudi Arabia (SA)": f"https://www.xbox.com/ar-SA/games/browse/ProductAddOns_{productCode}",
            # "Libya (LY)": f"https://www.xbox.com/ar-LY/games/browse/ProductAddOns_{productCode}",
            # "Egypt (EG)": f"https://www.xbox.com/ar-EG/games/browse/ProductAddOns_{productCode}",
            # "Jordan (JO)": f"https://www.xbox.com/ar-JO/games/browse/ProductAddOns_{productCode}",
            # "Lebanon (LB)": f"https://www.xbox.com/ar-LB/games/browse/ProductAddOns_{productCode}",
            # # ... add the rest
        }

        # Setup Chrome
        options = Options()
        options.add_argument("--headless")  # run without opening a window
        options.add_argument("--window-size=1920,1080")
        service = Service(os.path.abspath("core/chromedriver.exe"))

        driver = webdriver.Chrome(service=service, options=options)

        # Ensure the screenshot directory exists
        screenshot_dir = "screenshot"
        if not os.path.exists(screenshot_dir):
            os.makedirs(screenshot_dir)

        for region, url in links.items():
            print(f"Capturing prices for {region} from {url}")
            driver.get(url)
            script_element =driver.find_element(by='tag name', value='script')
            print(script_element)
            time.sleep(5)  # wait for page to load fully
            # Selenium itself does not provide direct access to Chrome DevTools Protocol (CDP) panels like the Network or Console tabs.
            # However, you can execute JavaScript or use driver.execute_cdp_cmd to interact with some DevTools features.
            # Example: Get browser console logs (if needed)
            logs = driver.get_log("browser")
            for entry in logs:
                print(entry)
            success = driver.save_screenshot(os.path.join(screenshot_dir, f"{region}.png"))
            if success:
                print(f"Screenshot for {region} saved successfully.")
            else:
                print(f"Failed to save screenshot for {region}.")
            time.sleep(2)  # be nice to the server

        driver.quit()
        
