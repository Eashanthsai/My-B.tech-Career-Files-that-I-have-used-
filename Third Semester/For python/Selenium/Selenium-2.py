from selenium import webdriver
import time

driver = webdriver.Chrome()
driver.get("https://example.com")
print("First page: ",driver.title)
time.sleep(10)

driver.get("https://quenq.com")
print("Second page: ",driver.title)
time.sleep(10)

driver.back()
print("After back: ",driver.title)
time.sleep(10)

driver.forward()
print("After forward: ",driver.title)
time.sleep(10)

driver.refresh()
print("After refresh: ",driver.title)
time.sleep(10)

driver.quit()
print("Browser closed successfully")