from selenium import webdriver

def open_blinkit():
 driver = webdriver.Chrome()
 driver.get("https://blinkit.com/")
 
 return driver