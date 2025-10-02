from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time

service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service)


invalid_emails = [
    "adminexample.com",       # ❌ Missing @
    "admin@@example.com",     # ❌ Double @
    "@example.com",           # ❌ Missing local part
    "admin@",                 # ❌ Missing domain
    "admin@example",          # ❌ Missing top-level domain
    "admin@example..com",     # ❌ Double dot in domain
    "admin@.example.com",     # ❌ Domain starts with dot
    "admin@example.com.",     # ❌ Domain ends with dot
    "admin@-example.com",     # ❌ Domain starts with hyphen
    "admin@example-.com",     # ❌ Domain ends with hyphen
    "admin@exam_ple.com",     # ❌ Underscore in domain (not allowed)
    "ad min@example.com",     # ❌ Space in local part
    "admin@exam ple.com",     # ❌ Space in domain
    "admin@.com",             # ❌ Only TLD, no domain name
    "admin@com",              # ❌ TLD missing dot
    "admin@#example.com",     # ❌ Special character in domain
    "admin!@example.com",     # ❌ Invalid character in local part (unless quoted)
    ".admin@example.com",     # ❌ Local part starts with dot
    "admin.@example.com",     # ❌ Local part ends with dot
    "admin..test@example.com",# ❌ Consecutive dots in local part
    "admin@example.c",        # ❌ TLD too short (1 char, must be ≥2)
    "admin@example.toolongtld", # ❌ Unreasonably long/invalid TLD
    "”admin”@example.com",    # ❌ Quotes not handled properly
    "admin@example,com",      # ❌ Comma instead of dot
    "admin@例子.com",          # ❌ Unicode domain (depends on system, often invalid if not using IDN rules)
]


driver.get("https://www.portal.etechviral.com/auth/login")
driver.maximize_window()
time.sleep(3)

pasword = driver.find_element(By.ID, "password")
pasword.send_keys("AdminPassword123")
pasword.send_keys(Keys. RETURN)


for email in invalid_emails:
    try:
        # Find the email input field
        email_field = driver.find_element(By.NAME, "email")  # change locator if needed
        email_field.clear()
        email_field.send_keys(email)
        email_field.send_keys(Keys.RETURN)  # trigger validation (moving focus out)

        time.sleep(1)  # wait for validation message to appear

        # Check for error message
        try:
            error_msg = driver.find_element(By.CLASS_NAME, "error-message")  # adjust locator
            print(f"❌ {email} → Validation message: {error_msg.text}")
        except:
            print(f"⚠️ {email} → No error message found (might be accepted wrongly!)")

    except Exception as e:
        print(f"⚠️ Could not test {email} → {e}")

driver.quit()