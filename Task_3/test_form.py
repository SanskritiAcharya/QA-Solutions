from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time
driver = webdriver.Chrome()
driver.maximize_window()
driver.get("https://chulo-solutions.github.io/qa-internship/")
time.sleep(2)

# Valid Data test
driver.find_element(By.ID, "username").send_keys("user123")
driver.find_element(By.ID, "password").send_keys("Test@1234")
driver.find_element(By.ID, "creditCard").send_keys("4111111111111111")
driver.find_element(By.ID, "telephone").send_keys("(123) 456-7890")

driver.find_element(By.TAG_NAME, "button").click()
time.sleep(2)
success_message = driver.find_element(By.CLASS_NAME, "success").text
assert "success" in success_message.lower()
# Invalid Username
driver.refresh()
time.sleep(1)
driver.find_element(By.ID, "username").send_keys("usr")
driver.find_element(By.TAG_NAME, "button").click()
error_message = driver.find_element(By.CLASS_NAME, "error").text
assert "username" in error_message.lower()
driver.quit()
