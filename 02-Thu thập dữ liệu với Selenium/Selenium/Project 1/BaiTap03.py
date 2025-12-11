from selenium import webdriver
from selenium.webdriver.common.by import By
import time

## Tìm danh sách họa sĩ lớn nhất trong nội dung & Lấy link và tên của từng họa sĩ.
# --- Khởi tạo trình duyệt ---
driver = webdriver.Chrome()  # Mở Chrome bằng Selenium

# --- Mở trang web danh sách họa sĩ ---
url = "https://en.wikipedia.org/wiki/List_of_painters_by_name"
driver.get(url)
time.sleep(5)  # Chờ 5 giây để trang load đầy đủ

# --- Lấy phần nội dung chính của trang ---
content_div = driver.find_element(By.ID, "mw-content-text")

# --- Lấy tất cả các thẻ <ul> trong nội dung ---
ul_tags = content_div.find_elements(By.TAG_NAME, "ul")
print("Số lượng UL trong content:", len(ul_tags))

# --- Chọn thẻ <ul> có nhiều <li> nhất ---
# Vì trang có nhiều danh sách <ul>, ta chọn danh sách dài nhất (thường là danh sách họa sĩ)
ul_painters = max(ul_tags, key=lambda ul: len(ul.find_elements(By.TAG_NAME, "li")))

# --- Lấy tất cả các thẻ <li> trong UL đó ---
li_tags = ul_painters.find_elements(By.TAG_NAME, "li")

# --- Lấy link và title từ thẻ <a> trong mỗi <li> ---
links = [li.find_element(By.TAG_NAME, "a").get_attribute("href") for li in li_tags]
titles = [li.find_element(By.TAG_NAME, "a").get_attribute("title") for li in li_tags]

# --- In ra kết quả ---
print("\n--- Links ---")
for link in links:
    print(link)

print("\n--- Titles ---")
for title in titles:
    print(title)

# --- Đóng trình duyệt ---
driver.quit()