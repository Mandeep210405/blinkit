import os
from datetime import datetime

def create_result_structure():
    now = datetime.now()

    date_folder = now.strftime("%d %m %Y")
    time_folder = now.strftime("%H%M%S")

    base_path = os.path.join(
        "Results",
        date_folder,
        time_folder,
        "WEB"
    )

    screenshots_path = os.path.join(base_path, "Screenshots")
    failed_path = os.path.join(screenshots_path, "Failed_Screenshots")
    verified_path = os.path.join(screenshots_path, "Verified_Screenshots")\
    
    founded_path = os.path.join(verified_path,"founded")
    NotFound_path = os.path.join(verified_path,"Not_Found")
    Available_path = os.path.join(verified_path,"Available")
    Not_Available_path = os.path.join(verified_path,"Not_Available")
    # create folders
    os.makedirs(failed_path, exist_ok=True)
    os.makedirs(verified_path, exist_ok=True)
    os.makedirs(founded_path, exist_ok=True)
    os.makedirs(NotFound_path, exist_ok=True)
    os.makedirs(Available_path, exist_ok=True)
    os.makedirs(Not_Available_path, exist_ok=True)

    return {
        "base": base_path,
        "log_file": os.path.join(base_path, "Web_execution.txt"),
        "excel_file": os.path.join(base_path, "WEB_Results.xlsx"),
        "failed_screenshots": failed_path,
        "verified_screenshots": verified_path,
        "time":time_folder,
        "founded":founded_path,
        "Not_Found":NotFound_path,
        "Available":Available_path,
        "Not_Available":Not_Available_path

    }