from openpyxl import Workbook, load_workbook
import os


def save_result(pincode, name, sku, directory, file_name, status, sheet_name="Results"):

    # ensure directory exists
    os.makedirs(directory, exist_ok=True)

    # full file path
    file_path = os.path.join(directory, file_name)

    product_text = f"{name}({sku})"

    # ---------- create or load workbook ----------
    if not os.path.exists(file_path):
        wb = Workbook()
        ws = wb.active
        ws.title = sheet_name
        ws.append(["Pincode", "SKU", "Status"])

    else:
        try:
            wb = load_workbook(file_path)
        except Exception:
            # corrupted file → recreate
            wb = Workbook()
            ws = wb.active
            ws.title = sheet_name
            ws.append(["Pincode", "SKU", "Status"])
        else:
            if sheet_name in wb.sheetnames:
                ws = wb[sheet_name]
            else:
                ws = wb.create_sheet(sheet_name)
                ws.append(["Pincode", "SKU", "Status"])

    # ---------- append data ----------
    ws.append([pincode, product_text, status])

    wb.save(file_path)