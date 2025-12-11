from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

## Tìm danh sách họa sĩ lớn nhất trong nội dung & Lấy tên của từng họa sĩ và in ra màn hình.
# Khởi tạo trình duyệt Chrome
driver = webdriver.Chrome()

# Vòng lặp qua các chữ cái từ A (65) đến Z (90) trong bảng ASCII
for i in range(65, 91):  # A-Z
    # Tạo URL cho từng trang Wikipedia theo chữ cái đầu
    url = f"https://en.wikipedia.org/wiki/List_of_painters_by_name_beginning_with_%22{chr(i)}%22"
    try:
        driver.get(url)  # Mở trang

        # Chờ tối đa 10 giây cho đến khi phần nội dung chính xuất hiện
        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.ID, "mw-content-text"))
        )

        # Lấy tất cả thẻ <ul> trong nội dung chính
        content_div = driver.find_element(By.ID, "mw-content-text")
        ul_tags = content_div.find_elements(By.TAG_NAME, "ul")

        # Chọn thẻ <ul> có nhiều <li> nhất (thường là danh sách họa sĩ)
        ul_painters = max(ul_tags, key=lambda ul: len(ul.find_elements(By.TAG_NAME, "li")))

        # Lấy tất cả thẻ <li> trong <ul> đó
        li_tags = ul_painters.find_elements(By.TAG_NAME, "li")

        # Lấy thuộc tính "title" của link trong mỗi <li> (tên họa sĩ)
        titles = [li.find_element(By.TAG_NAME, "a").get_attribute("title") for li in li_tags]

        # In ra kết quả theo từng chữ cái
        print(f"--- {chr(i)} ---")
        for title in titles:
            print(title)

    except Exception as e:
        # Nếu có lỗi (ví dụ trang không tồn tại), in ra thông báo lỗi
        print(f"Error at {chr(i)}: {e}")

# Đóng trình duyệt sau khi hoàn tất
driver.quit()