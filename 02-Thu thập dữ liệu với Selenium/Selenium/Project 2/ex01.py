from selenium import webdriver
import time

# Khởi tạo Firefox WebDriver
# Selenium sẽ tự động tìm geckodriver nếu đã được cài đặt và có trong PATH
driver = webdriver.Firefox()

# URL của trang web cần truy cập
url = 'http://pythonscraping.com/pages/javascript/ajaxDemo.html'

# Mở trang web bằng WebDriver
driver.get(url)

# In ra nội dung HTML của trang ngay sau khi tải (trước khi AJAX hoàn tất)
print("Before: ------------------------------------------\n")
print(driver.page_source)   # page_source: trả về toàn bộ mã HTML hiện tại của trang

# Tạm dừng chương trình 3 giây để chờ nội dung AJAX được tải về
# AJAX thường tải dữ liệu bất đồng bộ, nên cần chờ một khoảng thời gian
time.sleep(3)

# In ra nội dung HTML của trang sau khi AJAX đã tải xong
print("\n\n\n\nAfter: ------------------------------------------\n")
print(driver.page_source)

# Đóng trình duyệt để giải phóng tài nguyên
driver.quit()