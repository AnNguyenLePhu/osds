from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time
import pandas as pd

# Khởi tạo Firefox Driver (Selenium sẽ tự tìm geckodriver nếu đã cài đặt trong PATH)
driver = webdriver.Firefox()

# URL danh mục sản phẩm cần thu thập
url = 'https://nhathuoclongchau.com.vn/thuc-pham-chuc-nang/vitamin-khoang-chat'
driver.get(url)
time.sleep(2)  # Tạm dừng để trang tải xong

# Lấy thẻ <body> để thực hiện thao tác cuộn
body = driver.find_element(By.TAG_NAME, "body")

# Thử click nút "Xem thêm sản phẩm" nhiều lần để tải thêm dữ liệu
for _ in range(10):
    try:
        for button in driver.find_elements(By.TAG_NAME, "button"):
            if "Xem thêm" in button.text and "sản phẩm" in button.text:
                button.click()  # Click nút "Xem thêm sản phẩm"
                break
    except Exception as e:
        print(f"Lỗi: {e}")

# Cuộn xuống nhiều lần để kích hoạt lazy-loading (tải thêm sản phẩm)
for _ in range(50):
    body.send_keys(Keys.ARROW_DOWN)
    time.sleep(0.01)
time.sleep(2)  # Chờ thêm để dữ liệu tải xong

# Khởi tạo danh sách dữ liệu
stt, ten_san_pham, gia_ban, hinh_anh = [], [], [], []

# Tìm tất cả sản phẩm dựa vào nút "Chọn mua"
buttons = driver.find_elements(By.XPATH, "//button[text()='Chọn mua']")
print(f"Tìm thấy {len(buttons)} sản phẩm")

# Duyệt qua từng sản phẩm
for i, bt in enumerate(buttons, 1):
    # Quay ngược 3 cấp cha để lấy container của sản phẩm
    sp = bt
    for _ in range(3):
        sp = sp.find_element(By.XPATH, "./..")

    # Lấy thông tin sản phẩm
    tsp = sp.find_element(By.TAG_NAME, 'h3').text if sp.find_elements(By.TAG_NAME, 'h3') else ""  # Tên sản phẩm
    gsp = sp.find_element(By.CLASS_NAME, 'text-blue-5').text if sp.find_elements(By.CLASS_NAME, 'text-blue-5') else ""  # Giá bán
    ha  = sp.find_element(By.TAG_NAME, 'img').get_attribute('src') if sp.find_elements(By.TAG_NAME, 'img') else ""  # Link hình ảnh

    # Chỉ thêm vào danh sách nếu có tên sản phẩm
    if tsp:
        stt.append(i)
        ten_san_pham.append(tsp)
        gia_ban.append(gsp)
        hinh_anh.append(ha)

# Xuất dữ liệu ra file Excel
df = pd.DataFrame({
    "STT": stt,
    "Tên sản phẩm": ten_san_pham,
    "Giá bán": gia_ban,
    "Hình ảnh": hinh_anh
})

excel_path = r'C:\Users\Binh An\OneDrive\Máy tính\CODER\.vscode\Y3\MNM\osds-ht1b-an\02-Thu thập dữ liệu với Selenium\Selenium\Project 2\danh_sach_sp_LC.xlsx'
df.to_excel(excel_path, index=False)
print(f"✅ Đã lưu file: {excel_path}")

# Đóng trình duyệt
driver.quit()