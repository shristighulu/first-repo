#import necessary modules form selenium
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
import time

#set up the chrome driver using webdriver manager
driver=webdriver.Chrome(service=ChromeService(ChromeDriverManager().install()))

#open the desired url:
website_url="https://demoqa.com/alerts"

#open the website as :
driver.get(website_url)
time.sleep(3)

#maximize the window size
driver.maximize_window()
time.sleep(10)

#locate the alert button
click_me=driver.find_element(*(By.XPATH,"//button[@id='alertButton']"))
click_me.click()
time.sleep(5)
#---switch to alert
alert=driver.switch_to.alert

#--close the alert
alert.accept()

#extract the website title
website_title=driver.title
print(f" Website Title:{website_title}")




#close ythe webdriver instance 
driver.quit()
print("alert message is created successfully")