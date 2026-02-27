from locator.Locator import DashboardLocator
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
import time
import json
from utils.screenshot_util import take_screenshot
from utils.excel_writer import save_result
def PopUpOpener(wait):
    time.sleep(3)
    popupSelector = wait.until(EC.element_to_be_clickable(DashboardLocator.POPUP_OPENER))
    popupSelector.click()

def EnterPincode(driver,pincode,wait):
    
    # driver.find_element(*DashboardLocator.PINCODE_INPUT).send_keys(pincode)
    # SelectFristOption = wait.until(EC.element_to_be_clickable(DashboardLocator.PINCODE_SELECT))
    # SelectFristOption.click()
    driver.find_element(*DashboardLocator.PINCODE_INPUT).clear()
    driver.find_element(*DashboardLocator.PINCODE_INPUT).send_keys(pincode)

    # wait for dropdown options to appear
    options = wait.until(EC.presence_of_all_elements_located(DashboardLocator.PINCODE_SELECT))

    for option in options:
        if option.is_displayed():
            option.click()
            break

def search(driver,value,wait):
    try:
        wait.until(EC.invisibility_of_element_located((DashboardLocator.SEARCH_BAR_CLICK)))
    except:
        pass # If it's already gone, just continue
    find = wait.until(EC.element_to_be_clickable(DashboardLocator.SEARCH_BAR_CLICK))
    find.click()
    time.sleep(2)
    driver.find_element(*DashboardLocator.SEARCH_BAR).send_keys(value)


def scroll_until_loaded(driver, pause=1):
    last_height = driver.execute_script("return document.body.scrollHeight")

    while True:
        driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
        time.sleep(pause)

        new_height = driver.execute_script("return document.body.scrollHeight")

        if new_height == last_height:
            break

        last_height = new_height

def Extract_Specific_Product(driver, target_name, target_weight,paths,pin):
    product_cards = driver.find_elements(*DashboardLocator.ALL_PRODUCTS)
    matched_product = None
    screenshotname = target_name.replace(" ","_")
    screenshotname = str(pin)+"_"+screenshotname+target_weight+paths['time']
    for card in product_cards:
        try:
            current_name = card.find_element(*DashboardLocator.PRODUCT_NAME).text.strip()
            current_weight = card.find_element(*DashboardLocator.PRODUCT_WEIGHT).text.strip()
            
            if current_name == target_name and current_weight == target_weight:
                product_id = card.get_attribute("id")
                
                matched_product = {
                    "id": product_id,
                    "name": current_name,
                    "weight": current_weight
                }
                take_screenshot(driver, paths["founded"],screenshotname+"_FOUND")
                save_result(pin,target_name,target_weight,paths['base'],"WEB_Results.xlsx",status="Found")
                break 
                
        except Exception:
            continue

    if matched_product:
        with open("matched_product.json", "w") as f:
            json.dump(matched_product, f, indent=4)
        print(f"Success: Found and saved {target_name} ({target_weight})")
    else:
        print("No product found matching those exact details.")
        take_screenshot(driver, paths["Not_Found"],screenshotname+"_NOT_FOUND")
        save_result(pin,target_name,target_weight,paths['base'],"WEB_Results.xlsx",status="Not Found")
    return matched_product

def checkout(Product_id,wait,key,value,paths,driver,pin):
    screenshotname = key.replace(" ","_")
    screenshotname = str(pin)+"_"+screenshotname+value+paths['time']
    Look_that_Product = wait.until(EC.element_to_be_clickable((DashboardLocator.PRODUCT_ID[0],Product_id['id'])))
    Look_that_Product.click()

    try:
        avalibility = wait.until(EC.presence_of_element_located(DashboardLocator.ADD_TO_CART_LOCATOR))
        avalibility.click()
        take_screenshot(driver, paths["Available"],screenshotname+"_Available")
        save_result(pin,key,value,paths['base'],"WEB_Results.xlsx",status="Available")
        return True
    
    except TimeoutException:
        take_screenshot(driver, paths["Not_Available"],screenshotname+"NOT_Available")
        save_result(pin,key,value,paths['base'],"WEB_Results.xlsx",status="Not Available")
        return False

def open_Home_page(key,value,wait):

    redirect_to_home = wait.until(EC.element_to_be_clickable(DashboardLocator.Home_page))
    redirect_to_home.click()
    time.sleep(1)
    try:
        click_cart = wait.until(EC.element_to_be_clickable(DashboardLocator.clear_cart))
        click_cart.click()
        print(key+"_"+value+"_removing from cart")
        time.sleep(1)
        minussss = wait.until(EC.element_to_be_clickable(DashboardLocator.minusssss))
        minussss.click()
        print(key+"_"+value+"_Removed")
    except:
        print(key+"_"+value+"_item was not available or out of stock")
    


