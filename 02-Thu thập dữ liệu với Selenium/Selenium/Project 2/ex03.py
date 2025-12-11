from selenium import webdriver
from selenium.webdriver.common.by import By
import time

# Khởi tạo Firefox Driver (Selenium sẽ tự tìm geckodriver nếu đã cài đặt trong PATH)
driver = webdriver.Firefox()

# Truy cập vào trang web chứa form
url = 'http://pythonscraping.com/pages/files/form.html'
driver.get(url)
time.sleep(2)  # Tạm dừng 2 giây để trang tải xong

# Điền thông tin vào ô "firstname"
driver.find_element(By.NAME, "firstname").send_keys("Nhat Tung")
time.sleep(1)  # Nghỉ 1 giây để mô phỏng thao tác người dùng

# Điền thông tin vào ô "lastname"
driver.find_element(By.NAME, "lastname").send_keys("Le")

# Chờ 2 giây rồi submit form
time.sleep(2)
driver.find_element(By.XPATH, "//input[@type='submit']").click()

# Chờ 5 giây để quan sát kết quả sau khi submit
time.sleep(5)

# Đóng trình duyệt
driver.quit()