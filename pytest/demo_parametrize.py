 #import necessary modules form selenium
import pytest
from selenium import webdriver

from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
import time

#set up the chrome driver using webdriver manager
@pytest.fixture()
def driver():

    driver=webdriver.Chrome(service=ChromeService(ChromeDriverManager().install()))
    driver.implicitly_wait(10)
    yield driver
    driver.quit()
    
@pytest.mark.parametrize("username,password", [("TestQA", "password"), ("user1", "password1"), ("testuser", "testpass")])
def test_login(driver,username,password):
    driver.get(" https://sagar-test-qa.vercel.app/")
    username_field=driver.find_element(By.XPATH,"//input[@id='username'] ")
    password_field=driver.find_element(By.XPATH,"//input[@id='password'] ")
    login_button=driver.find_element(By.XPATH,"//button[normalize-space()='Login']")
    username_field.send_keys(username)
    password_field.send_keys(password)
    login_button.click()
    time.sleep(5)
    
    #
    try:
        #check if an alert is present
        alert=driver.switch_to.alert
        alert_text=alert.text
        assert "Invalid username or password" in alert_text
        print(f"Invalid username or password for {username}")
    
    except:
        #if no alert then login successful
        time.sleep(5)
        page_source=driver.page_source
        assert "Welcome to the Dashboard" in page_source, f"Login failed for {username}, no welcome message found"
        print(f"Login is successful for {username}")
            

    
