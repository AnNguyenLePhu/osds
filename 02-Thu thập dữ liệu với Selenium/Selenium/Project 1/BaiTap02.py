from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

## Thu thập tất cả các link dẫn đến các trang con (danh sách họa sĩ theo từng chữ cái)
# --- Khởi tạo webdriver ---
driver = webdriver.Chrome()  # Mở trình duyệt Chrome bằng Selenium

# --- Mở trang Wikipedia chứa danh sách họa sĩ ---
url = "https://en.wikipedia.org/wiki/List_of_painters_by_name"
driver.get(url)

# --- Chờ phần nội dung chính xuất hiện thay vì dùng sleep cứng ---
WebDriverWait(driver, 10).until(
    EC.presence_of_element_located((By.ID, "mw-content-text"))
)

# --- Lấy tất cả các thẻ <a> có title chứa "List of painters" ---
# Các link này chính là liên kết đến từng trang danh sách họa sĩ theo chữ cái (A, B, C...)
tags = driver.find_elements(By.XPATH, "//a[contains(@title,'List of painters')]")

# --- Tạo danh sách liên kết, loại bỏ trùng lặp ---
# Dùng set comprehension để loại bỏ trùng lặp, sau đó chuyển thành list
links = list({tag.get_attribute("href") for tag in tags})

# --- Xuất thông tin ---
print("\n--- Danh sách links ---")
for link in links:
    print(link)

# --- Đóng webdriver ---
driver.quit()