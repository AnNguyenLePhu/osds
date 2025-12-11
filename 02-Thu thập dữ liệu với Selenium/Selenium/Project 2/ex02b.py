from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import pandas as pd
import time
from datetime import datetime

# --- Hàm tiện ích để lấy text hoặc attribute an toàn ---
def safe_get(el, selector, by=By.CSS_SELECTOR, attr=None):
    try:
        e = el.find_element(by, selector)
        return e.get_attribute(attr).strip() if attr else e.text.strip()
    except:
        return ""

# --- 1. Khởi tạo Firefox Driver ---
driver = webdriver.Firefox()
url = "https://thegioikimcuong.vn/collections/kim-cuong-lucky-star"
driver.get(url)

print("🔍 Đang truy cập trang danh sách sản phẩm...")

# --- 2. Chờ trang load sản phẩm ---
WebDriverWait(driver, 20).until(
    EC.presence_of_all_elements_located((By.CSS_SELECTOR, "div.product-lists-item"))
)

# --- 3. Cuộn xuống để load thêm sản phẩm (nếu có lazy load) ---
for _ in range(2):  # cuộn 2 lần
    driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
    time.sleep(5)

# --- 4. Lấy danh sách sản phẩm ---
product_blocks = driver.find_elements(By.CSS_SELECTOR, "div.product-lists-item")
print(f"✅ Tìm thấy {len(product_blocks)} sản phẩm.")

data_list = []

for product in product_blocks:
    item = {
        "ID sản phẩm": product.get_attribute("data-id"),
        "Tên sản phẩm": safe_get(product, "h2.listproduct__item__title a"),
        "Giá hiện tại": safe_get(product, "div.listproduct__item span"),
        "Link ảnh": safe_get(product, "img", attr="data-src") or safe_get(product, "img", attr="src"),
        "Thông số": [li.text for li in product.find_elements(By.CSS_SELECTOR, "ul.listproduct__item__list li")]
    }

    # Xử lý link ảnh thiếu https
    if item["Link ảnh"].startswith("//"):
        item["Link ảnh"] = "https:" + item["Link ảnh"]

    # Trạng thái còn hàng/hết hàng
    sold_out_flags = product.find_elements(By.CSS_SELECTOR, ".sold-out")
    item["Trạng thái"] = "Hết hàng" if sold_out_flags else "Còn hàng"

    data_list.append(item)

# --- 5. Xuất ra Excel ---
if data_list:
    df = pd.DataFrame(data_list)
    cols = ['ID sản phẩm','Tên sản phẩm', 'Giá hiện tại', 'Link ảnh', 'Thông số']
    df = df[[c for c in cols if c in df.columns]]

    # Lưu vào đường dẫn bạn yêu cầu
    excel_name = r"C:\Users\Binh An\OneDrive\Máy tính\CODER\.vscode\Y3\MNM\osds-ht1b-an\02-Thu thập dữ liệu với Selenium\Selenium\Project 2\Danh_sach_san_pham_kim_cuong_lucky_star.xlsx"
    df.to_excel(excel_name, index=False)

    print("\n--- KẾT QUẢ MẪU ---")
    print(df.head())
    print(f"\n✅ Đã lưu thành công file: {excel_name}")
else:
    print("❌ Không lấy được dữ liệu nào.")

driver.quit()