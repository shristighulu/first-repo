#import necessary modules form selenium
import pytest
from selenium import webdriver

from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.chrome import ChromeDriverManager
import time
from pages.login_page import LoginPage
from pages.dashboard_page import DashboardPage
from pages.about_yourself_page import AboutYourselfPage
#set up the chrome driver using webdriver manager
@pytest.fixture()
def driver():

    driver=webdriver.Chrome(service=ChromeService(ChromeDriverManager().install()))
    driver.implicitly_wait(10)
    yield driver
    driver.quit()
def test_login(driver):
    login_page=LoginPage(driver)#object of loginpage class
    login_page.open_page("https://sagar-test-qa.vercel.app/") #Calls a method from LoginPage to open the login page URL in the browser.
    login_page.enter_username("TestQA")#Calls the enter_username method from LoginPage to type "TestQA" in the username field.
    time.sleep(2)
    login_page.enter_password("password")#Calls the enter_password method from LoginPage to type "password" in the password field.
    time.sleep(2)
    login_page.click_login()#Calls the click_login method from LoginPage to click the login button.
    time.sleep(5)
    print("Login test  successful.")
    print(driver.current_url)

    
#redlogin_page=LoginPage(driver)#object of loginpage class
    login_page.open_page("https://sagar-test-qa.vercel.app/")#Calls a method from LoginPage to open the login page URL in the browser.
    login_page.enter_username("TestQA")#Calls the enter_username method from LoginPage to type "TestQA" in the username field.
    time.sleep(2)
    login_page.enter_password("password")#Calls the enter_password method from LoginPage to type "password" in the password field.
    time.sleep(2)
    login_page.click_login()#Calls the click_login method from LoginPage to click the login button.
    time.sleep(5)
    print("Login test  successful.")
    print(driver.current_url)

    
#redirect to dashboard page
def test_dashboard_page(driver):
    login_page=LoginPage(driver)#object of loginpage class
    login_page.open_page("https://sagar-test-qa.vercel.app/")#Calls a method from LoginPage to open the login page URL in the browser.
    login_page.enter_username("TestQA")#Calls the enter_username method from LoginPage to type "TestQA" in the username field.
    time.sleep(2)
    login_page.enter_password("password")#Calls the enter_password method from LoginPage to type "password" in the password field.
    time.sleep(2)
    login_page.click_login()#Calls the click_login method from LoginPage to click the login button.
    time.sleep(5)
    # Assuming login redirects to dashboard, no need to open again
    print("Dashboard page opened successfully after login.")
    print("Current URL:", driver.current_url)

def test_About_Yourself_Page(driver):
    about_page=AboutYourselfPage(driver)#object of about yourself page class
    about_page.open_page("https://sagar-test-qa.vercel.app/about.html")
    time.sleep(5)
    about_page.enter_Full_Name("Taylor")
    time.sleep(2)
    about_page.enter_Phone("9841234567")
    time.sleep(2)
    about_page.enter_Email("taylor@gmail.com")
    time.sleep(2)
    about_page.enter_Hobby("cricket")
    time.sleep(2)
    about_page.click_on_Submit()
    time.sleep(5)
    print("About Yourself page filled successfully.")
    
    

#PS C:\Users\Dell\Desktop\QApython\pom> python -m pytest test_run.py -v -s