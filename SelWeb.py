from selenium import webdriver
import time

driver = webdriver.Chrome()

driver.get("https://www.google.com")

expected_title = "Google"
actual_title = driver.title

if actual_title == expected_title:
    print("Page verified successfully")
else:
    print("Page verification failed")

time.sleep(3)
driver.quit()
