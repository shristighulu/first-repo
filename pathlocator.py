#import necessary modules form selenium
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
import time

#set up the chrome driver using webdriver manager
driver=webdriver.Chrome(service=ChromeService(ChromeDriverManager().install()))

#open the desired url:
website_url="https://www.saucedemo.com/"

#open the website as :
driver.get(website_url)
time.sleep(3)

#maximize the window size
driver.maximize_window()
#time.sleep(10)

#find and locate the path using their Xpath value
user_name=driver.find_element(By.XPATH,"//input[@id='user-name']")
password=driver.find_element(By.XPATH,"//input[@id='password']")
log_in=driver.find_element(By.XPATH,"//input[@id='login-button']")

#fill the form
user_name.send_keys("standard_user")
time.sleep(3)
password.send_keys("secret_sauce")
#time.sleep(7)
log_in.click()
time.sleep(7)

 #extract the website title
website_title=driver.title
print(f" Website Title:{website_title}")




#close ythe webdriver instance 
driver.quit()