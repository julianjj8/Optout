import undetected_chromedriver as uc
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
import time

EXTENSION_PATH = "/Users/julian/Desktop/optout/extensions"
CAPSOLVER_WAIT = 15

def opt_out_thatsthem(first_name, last_name, street, city, state, zipcode, email, phone):
    options = uc.ChromeOptions()
    options.add_argument(f"--load-extension={EXTENSION_PATH}")
    
    driver = uc.Chrome(headless=False, options=options, version_main=148)
    
    try:
        driver.get("https://thatsthem.com/optout")
        time.sleep(10)
        
        driver.find_element(By.CSS_SELECTOR, "input[placeholder='John Smith']").send_keys(f"{first_name} {last_name}")
        driver.find_element(By.CSS_SELECTOR, "input[placeholder='123 Main St']").send_keys(street)
        driver.find_element(By.CSS_SELECTOR, "input[placeholder='Seattle']").send_keys(city)
        Select(driver.find_element(By.CSS_SELECTOR, "select")).select_by_visible_text(state)
        driver.find_element(By.CSS_SELECTOR, "input[placeholder='98101']").send_keys(zipcode)
        driver.execute_script("window.scrollBy(0, 400)")
        time.sleep(1)
        driver.find_element(By.CSS_SELECTOR, "input[placeholder='john@example.com']").send_keys(email)
        driver.find_element(By.CSS_SELECTOR, "input[placeholder='(206) 555-1234']").send_keys(phone)
        
        time.sleep(CAPSOLVER_WAIT)
        driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()
        time.sleep(5)
        print("Opt-out submitted successfully")
    
    finally:
        driver.quit()

if __name__ == "__main__":
    opt_out_thatsthem(
        first_name="First",
        last_name="Last",
        street="123 Main St",
        city="City",
        state="State",
        zipcode="00000",
        email="email",
        phone="0000000000"
    )