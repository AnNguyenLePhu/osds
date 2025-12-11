from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time
import getpass

# Khởi tạo Chrome Driver
driver = webdriver.Chrome()

# Truy cập trang login Reddit
driver.get("https://www.reddit.com/login/")
time.sleep(5)  # đợi trang load

# Nhập username và password
username = input("Nhập username: ")
password = getpass.getpass("Nhập mật khẩu: ")

driver.find_element(By.NAME, "username").send_keys(username)
driver.find_element(By.NAME, "password").send_keys(password + Keys.ENTER)

time.sleep(10)  # đợi xử lý login

# Nếu muốn truy cập trang post bài
# driver.get("https://www.reddit.com/user/tungit2024/submit/?type=TEXT")
# time.sleep(5)

driver.quit()