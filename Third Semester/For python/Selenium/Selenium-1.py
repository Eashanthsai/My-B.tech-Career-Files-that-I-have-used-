from selenium import webdriver
import time
driver = webdriver.Chrome()
driver.get("https://quenq.com")
print("Website opened Successfully")
print("Page Title : " ,driver.title)
time.sleep(30)
driver.quit()