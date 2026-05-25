import undetected_chromedriver as uc
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
import time

options = uc.ChromeOptions()
options.add_argument(f"--load-extension=/Users/julian/Desktop/optout/extensions")

driver = uc.Chrome(headless=False, options=options, version_main=148)

driver.get("https://thatsthem.com/optout")
time.sleep(10)

driver.find_element(By.CSS_SELECTOR, "input[placeholder='John Smith']").send_keys("First Last")
driver.find_element(By.CSS_SELECTOR, "input[placeholder='123 Main St']").send_keys("Street")
driver.find_element(By.CSS_SELECTOR, "input[placeholder='Seattle']").send_keys("City")
Select(driver.find_element(By.CSS_SELECTOR, "select")).select_by_visible_text("State")
driver.find_element(By.CSS_SELECTOR, "input[placeholder='98101']").send_keys("Zip")
driver.execute_script("window.scrollBy(0, 400)")
time.sleep(1)
driver.find_element(By.CSS_SELECTOR, "input[placeholder='john@example.com']").send_keys("email")
driver.find_element(By.CSS_SELECTOR, "input[placeholder='(206) 555-1234']").send_keys("phone")

print("Waiting for capsolver")
time.sleep(15)

print("Submitting...")
driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()
time.sleep(5)

driver.quit()