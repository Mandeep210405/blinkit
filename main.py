from config.landing import open_blinkit
from pages import Dashboard
from selenium.webdriver.support.ui import WebDriverWait
from utils.logger import setup_logger
from utils.older_structure import create_result_structure
from utils.screenshot_util import take_screenshot
from utils.sheet_reader import read_data

def main():
 
 paths = create_result_structure()

#  pins = [560001,560002,560003,560004,560005]

#  Product = {
#    "Shareat Foochka Millets Pani Puri":"200 g",
#    "Shareat Whole Wheat Foochka Pani Puri": "200 g",
#    "Shareat Wheat Foochka Pani Puri":"1 kg",
#    "Shareat Foochka Mint":"200 g",
#    "Shareat Sweet & Spicy Pani Puri":"200 g",
#    "Shareat Get Set Treat Pani Puri":"180 g"
#  }

 pins, Product = read_data(r"config\Pincode_And_SKU_Read.xlsx")

 logger = setup_logger(paths["log_file"])
 
 driver =  open_blinkit()
 wait = WebDriverWait(driver,3)

 for pin in pins:
  logger.info("Entering pincode")
  Dashboard.EnterPincode(driver,pin,wait)
  logger.info("Excecuting for search method")
  for key,value in Product.items():
   Dashboard.search(driver,key,wait)
   logger.info("Scrolling")
   Dashboard.scroll_until_loaded(driver)
   logger.info("Extracting")
#    Dashboard.Extract(driver)
   product_id = Dashboard.Extract_Specific_Product(driver,key,value,paths,pin)
   if product_id:
     item = Dashboard.checkout(product_id,wait,key,value,paths,driver,pin)
     if item:
      print(product_id['name']+"_"+product_id['weight']+" _taken")
     else:
      print(product_id['name']+"_"+product_id['weight']+" _out of stock")
   else:
     print(key+" "+value+" "+" _not available")
   
   print("redirecting to home page")
   Dashboard.open_Home_page(key,value,wait)
  print("starting for new pincode")
  Dashboard.PopUpOpener(wait)
 
 input("Enter")
 driver.quit()

if __name__ == "__main__":
    main()