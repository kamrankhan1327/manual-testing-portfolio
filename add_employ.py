from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.support.ui import Select, WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service)
wait = WebDriverWait



driver.get("https://www.portal.etechviral.com/auth/login")
driver.maximize_window()
time.sleep(3)

driver.find_element(By.ID, "email" ).send_keys("admin@example.com")
password = driver.find_element(By.ID, "password") 
password.send_keys("AdminPassword123")
password.send_keys(Keys. RETURN)
time.sleep(3)

driver.find_element(By. XPATH, "/html/body/main/div/div/div[2]/div/div[2]/a[3]/li/span[2]").click()
time.sleep(3)
driver.find_element(By.XPATH, "/html/body/main/div/main/div[2]/div[2]/div[2]/button/span").click()
time.sleep(3)


driver.find_element(By.ID, "«r36»-form-item").send_keys("John Wick")


driver.find_element(By.ID, "«r37»-form-item").send_keys("mrwick@yopmail.com")
driver.find_element(By.ID, "«r38»-form-item").send_keys("03405656656")
driver.find_element(By.ID, "«r39»-form-item").send_keys("Islamabad Pakistan")

driver.find_element(By.ID, "joinDate").click()
time.sleep(6)
driver.find_element(By.XPATH, "//select[@aria-label='Choose the Month']").click()


dropdown = driver.find_element(By.XPATH, "//select[@aria-label='Choose the Month']")
month_select = Select(dropdown)
month_select.select_by_index(10)

drop_down = driver.find_element(By.XPATH, "//select[@aria-label='Choose the Year']")
year_select = Select(drop_down)
year_select.select_by_value("2024")

driver.find_element(By.XPATH, "button[aria-label='Sunday, November 17th, 2024']").click()



















time.sleep(10)
driver.quit()