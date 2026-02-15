import time

from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.support.ui import WebDriverWait
from webdriver_manager.chrome import ChromeDriverManager


# 1️⃣ Create Chrome driver
driver = webdriver.Chrome(
    service=ChromeService(ChromeDriverManager().install())
)

# 2️⃣ Open the website
website_url = "https://www.mindrisers.com.np/"
driver.get(website_url)

# 3️⃣ Maximize browser window
driver.maximize_window()

# 4️⃣ Wait until the page is fully loaded (IMPORTANT)
WebDriverWait(driver, 15).until(
    lambda d: d.execute_script("return document.readyState") == "complete"
)

# 5️⃣ Small pause so dynamic content starts loading
time.sleep(2)

# 6️⃣ Get initial page height
last_height = driver.execute_script(
    "return document.body.scrollHeight;"
)

# 7️⃣ Scroll down until no more content loads
while True:
    # Scroll to bottom
    driver.execute_script(
        "window.scrollTo(0, document.body.scrollHeight);"
    )

    # Wait for new content to load
    time.sleep(2)

    # Get new height after scrolling
    new_height = driver.execute_script(
        "return document.body.scrollHeight;"
    )

    # If height didn’t change → stop scrolling
    if new_height == last_height:
        break

    last_height = new_height

# 8️⃣ Extract page title (example validation)
print("Page Title:", driver.title)

# 9️⃣ Keep browser open for a few seconds
time.sleep(5)

# 🔟 Close browser
driver.quit()
