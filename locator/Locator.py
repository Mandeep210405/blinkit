from selenium.webdriver.common.by import By

class DashboardLocator:
    PINCODE_INPUT = (By.CLASS_NAME, "LocationSearchBox__InputSelect-sc-1k8u6a6-0")
    PINCODE_SELECT = (By.CLASS_NAME, "address-container-v1")
    POPUP_OPENER = (By.CLASS_NAME,"LocationBar__Container-sc-x8ezho-6")
    SEARCH_BAR = (By.CLASS_NAME,"SearchBarContainer__Input-sc-hl8pft-3")
    SEARCH_BAR_CLICK = (By.XPATH,"//a[contains(@class,'SearchBar__Button')]")
    PRODUCT_NAME = (By.CLASS_NAME,"tw-text-300")
    PRODUCT_WEIGHT = (By.CLASS_NAME,"tw-text-200")

    ALL_PRODUCTS = (By.CSS_SELECTOR, 'div[role="button"][data-pf="reset"]')
    PRODUCT_NAME = (By.CLASS_NAME, "tw-font-semibold")
    PRODUCT_WEIGHT = (By.CLASS_NAME, "tw-font-medium")

    PRODUCT_ID = (By.ID,"id")
    ADD_TO_CART_LOCATOR = (By.XPATH, "//div[@role='button']//div[text()='Add to cart']")

    Home_page = (By.CLASS_NAME,"BlinkitLogo__LogoContainer-sc-xocpjl-0")

    clear_cart = (By.CLASS_NAME,"CartButton__Button-sc-1fuy2nj-5")

    minusssss = (By.CLASS_NAME,"AddToCart__AddMinusIcon-sc-17ig0e3-9")