#import necessary modules form selenium
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
import time

#set up the chrome driver using webdriver manager
driver=webdriver.Chrome(service=ChromeService(ChromeDriverManager().install()))

#open the desired url:
website_url="https://filebin.net/"

#open the website as :
driver.get(website_url)
time.sleep(3)
#maximize the window size 
driver.maximize_window()
time.sleep(3)
#upload the fike
select_file_to_uplaod=driver.find_element(*(By.XPATH,"//input[@id='fileField']"))
select_file_to_uplaod.send_keys("c:/Users/Dell/Pictures/nezuko.jpg")
time.sleep(10)

#downlaod file:
drop_down_more_menu=driver.find_element(*(By.XPATH,"//a[@id='dropdownFileMenuButton']"))
drop_down_more_menu.click()
time.sleep(3)

download_file=driver.find_element(*(By.XPATH,"//a[normalize-space()='Download file']"))
download_file.click()
time.sleep(3)

proceed_to_downlaod=driver.find_element(By.XPATH,"///html/body/div[3]/p/a[2]")
proceed_to_downlaod.click()
time.sleep(10)




#extract the  website title
website_title=driver.title
print(f" Website Title:{website_title}")

#close the webdriver instance 
driver.quit()