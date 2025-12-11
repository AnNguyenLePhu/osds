from selenium import webdriver
from selenium.webdriver.common.by import By
import time

# Khởi tạo driver và truy cập URL
driver = webdriver.Firefox()
driver.get('https://apps.lms.hutech.edu.vn/authn/login?next')
time.sleep(3)
# Nhập thông tin đăng nhập
driver.find_element(By.ID, "emailOrUsername").send_keys('2386400763')
time.sleep(2)
driver.find_element(By.ID, "password").send_keys("0382487268enn")
time.sleep(1)
# Click nút đăng nhập
driver.find_element(By.ID, "sign-in").click()

time.sleep(5)
driver.quit()