#Import webdriver from Selenium
from selenium import webdriver
import time

from selenium.webdriver import Keys
from selenium.webdriver.common.by import By

#Use Chrome Driver
driver = webdriver.Chrome()
driver.get("https://www.myntra.com")

driver.maximize_window()

#Set Timer
time.sleep(5)

#Set Input
input = driver.find_element(By.CLASS_NAME,'desktop-searchBar')
input.send_keys('shoes')

#Create click on search button
button = driver.find_element(By.CLASS_NAME,'desktop-submit')
button.click()

#Timer
time.sleep(5)

#Creates list of all products
list = driver.find_elements(By.XPATH,"//h3[@class='product-brand']")

#Use For Loop to get list of products
for i in list:
    print(i.text)

#Quit the Web driver
driver.quit()
