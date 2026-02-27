import os
from datetime import datetime

def take_screenshot(driver, destination_path, name_prefix="screenshot"):

    try:
        os.makedirs(destination_path, exist_ok=True)

        timestamp = datetime.now().strftime("%H%M%S_%f")[:-3]

        file_name = f"{name_prefix}_{timestamp}.png"

        full_path = os.path.join(destination_path, file_name)

        driver.save_screenshot(full_path)

        return full_path

    except Exception as e:
        print(f"Screenshot failed: {e}")
        return None