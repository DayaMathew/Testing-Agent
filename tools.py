from selenium import webdriver
from selenium.webdriver.common.by import By
import time


def universal_test(url):

    driver = webdriver.Chrome()
    driver.maximize_window()

    try:
        driver.get(url)
        time.sleep(3)

        title = driver.title

        links = len(driver.find_elements(By.TAG_NAME, "a"))
        inputs = len(driver.find_elements(By.TAG_NAME, "input"))
        buttons = len(driver.find_elements(By.TAG_NAME, "button"))
        images = len(driver.find_elements(By.TAG_NAME, "img"))
        forms = len(driver.find_elements(By.TAG_NAME, "form"))

        # Detect login-like fields
        password_fields = len(
            driver.find_elements(By.XPATH, "//input[@type='password']")
        )

        screenshot = "website_test.png"
        driver.save_screenshot(screenshot)

        # Smart Status
        if title == "":
            status = "⚠️ No page title found"

        elif links == 0:
            status = "⚠️ No links found"

        elif password_fields > 0:
            status = "✅ Login page detected"

        else:
            status = "✅ Website tested successfully"

    except Exception as e:

        title = "N/A"
        links = 0
        inputs = 0
        buttons = 0
        images = 0
        forms = 0
        screenshot = ""
        status = f"❌ Error: {str(e)}"

    driver.quit()

    return {
        "title": title,
        "links": links,
        "inputs": inputs,
        "buttons": buttons,
        "images": images,
        "forms": forms,
        "screenshot": screenshot,
        "status": status
    }