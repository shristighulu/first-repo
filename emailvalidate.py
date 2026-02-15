#import necessary modules form selenium
import re
import random
import string
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
import time

#set up the chrome driver using webdriver manager
driver=webdriver.Chrome(service=ChromeService(ChromeDriverManager().install()))

#define the function for valid email:
def is_valid_email(email):
    try:
        #check the formt using the re
        email_pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        if re.search(email_pattern,email):
            return True
        else:
            return False
    except Exception as e:
        print(e)
        return False

#open the desired url:
website_url="https://www.mindrisers.com.np/contact-us"

#open the website as :
driver.get(website_url)
time.sleep(3)

#maximize the window size
driver.maximize_window()
#time.sleep(3)

#set the scroll parameter
target_y=6000
scroll_distance=1000
current_y=0
#loop to keep scrolling
while current_y < target_y:
    driver.execute_script(f"window.scrollBy(0, {scroll_distance});")
    current_y +=scroll_distance
    time.sleep(5)

#interact with the path locator
name_field=driver.find_element(*(By.XPATH,"//input[@placeholder='Name']"))
email_field=driver.find_element(*(By.XPATH,"//input[@placeholder='Email']"))

#function to defone the random data
def generate_random_email():
    domain="automation.com"
    email_length=5
    random_string=''.join(random.choice(string.ascii_lowercase)for _ in range(email_length))
    email=random_string +  "@"+domain
    return email

def generate_random_name():
    return''.join(random.choices(string.ascii_letters,k=8))
#generate random data
name=generate_random_name()
email=generate_random_email()
time.sleep(0.75)

#check the first name is not empty
if not name:
    print("Name cannot be empty")
    
#clear the field and give the parameter as:
name_field.clear()
name_field.send_keys(name)
time.sleep(5)
#check emial validation
if is_valid_email(email):
    print("email is valid")
else:
    print("invalid email")
#clear the field nd give the parameter as:
email_field.clear()
email_field.send_keys(name)
    



#extract the website title
website_title=driver.title
print(f" Website Title:{website_title}")

#close ythe webdriver instance 
driver.quit()