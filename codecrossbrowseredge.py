#import the necessary modules from sleenium
from selenium import webdriver
from selenium.webdriver.edge.service import Service as EdgeService
from webdriver_manager.microsoft import EdgeChromiumDriverManager
import time


#set up the edge driver
driver=webdriver.Edge(service=EdgeService(EdgeChromiumDriverManager().install()))
# try the url as  u wqnat to open as
website_url=" https://www.mindrisers.com.np/"
#open the website url
driver.get(website_url)
time.sleep(3)
#maximize the window
driver.maximize_window()
time.sleep(7)
#extract the website title
website_title=driver.title
print(f"Website Title:{website_title}")

#close the druver instance:
driver.quit()
