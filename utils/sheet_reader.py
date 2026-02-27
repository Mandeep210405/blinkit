from openpyxl import load_workbook


def read_data(file_path,
              pincode_sheet="Pincodes",
              sku_sheet="SKUs"):

    wb = load_workbook(file_path, data_only=True)

    # ---------- PINCODES ----------
    pins = []
    ws_pin = wb[pincode_sheet]

    for row in ws_pin.iter_rows(min_row=2, values_only=True):
        if row[0]:
            pins.append(int(row[0]))

    # ---------- PRODUCTS ----------
    products = {}
    ws_sku = wb[sku_sheet]

    for row in ws_sku.iter_rows(min_row=2, values_only=True):
        sku_text = row[1]

        if not sku_text:
            continue

        # extract product name
        name = sku_text.split("(")[0].strip()

        # extract weight
        weight = sku_text.split(")")[-1].strip()
        weight = weight.split("-")[0].strip()

        products[name] = weight

    return pins, products