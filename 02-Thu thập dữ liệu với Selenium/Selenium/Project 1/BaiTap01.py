from selenium import webdriver
from selenium.webdriver.common.by import By
import time

## Thu thập tất cả các đường link xuất hiện trên trang (bao gồm cả link nội bộ và ngoài Wikipedia)
# --- Khởi tạo WebDriver ---
driver = webdriver.Chrome()  # Mở trình duyệt Chrome bằng Selenium

# --- Mở trang web ---
# Thay "ĐỊA_CHỈ_TRANG_WEB_CỦA_BẠN" bằng liên kết thực tế nếu muốn đổi trang
url = "https://en.wikipedia.org/wiki/List_of_painters_by_name"
driver.get(url)

# --- Chờ trang load ---
time.sleep(10)  # Chờ 10 giây để trang tải đầy đủ (cách này đơn giản nhưng không tối ưu)

# --- Lấy tất cả các thẻ <a> trên trang ---
tags = driver.find_elements(By.TAG_NAME, "a")

# --- Tạo danh sách các liên kết từ thuộc tính href ---
links = [tag.get_attribute("href") for tag in tags]

# --- Xuất thông tin ra màn hình ---
for link in links:
    print(link)

# --- Đóng WebDriver ---
driver.quit()