# Import các thư viện cần thiết
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.common.exceptions import NoSuchElementException
import time, re, pandas as pd


## Lấy thông tin chi tiết của tối đa 20 họa sĩ.
# --- Định nghĩa các hằng số ---
DATE_PATTERN = r'[0-9]{1,2}\s+[A-Za-z]+\s+[0-9]{4}'   # Regex để tìm ngày tháng (VD: 12 March 1889)
MAX_PAINTERS = 20                                     # Giới hạn số lượng họa sĩ cần lấy dữ liệu
driver = webdriver.Chrome()                           # Khởi tạo trình duyệt Chrome bằng Selenium

# --- Hàm tiện ích ---
def safe_find(xpath):
    """
    Tìm phần tử theo XPATH, nếu không có thì trả về chuỗi rỗng.
    Tránh lỗi NoSuchElementException khi phần tử không tồn tại.
    """
    try:
        return driver.find_element(By.XPATH, xpath).text
    except NoSuchElementException:
        return ""

def extract_date(text):
    """
    Trích xuất ngày tháng từ chuỗi văn bản theo mẫu DATE_PATTERN.
    Nếu không tìm thấy thì trả về chuỗi rỗng.
    """
    m = re.search(DATE_PATTERN, text)
    return m.group(0) if m else ""

# --- I. Lấy danh sách link các họa sĩ ---
letter = "F"   # Chọn chữ cái đầu của tên họa sĩ (ở đây là F)
url = f"https://en.wikipedia.org/wiki/List_of_painters_by_name_beginning_with_%22{letter}%22"
driver.get(url)          # Mở trang Wikipedia chứa danh sách họa sĩ
time.sleep(3)            # Chờ 3 giây để trang load xong

# Lấy danh sách <ul> thứ 2 trong phần nội dung chính (chứa danh sách họa sĩ)
ul = driver.find_element(By.ID,"mw-content-text").find_elements(By.TAG_NAME,"ul")[1]

# Lấy tất cả các link đến trang cá nhân của từng họa sĩ
all_links = [li.find_element(By.TAG_NAME,"a").get_attribute("href") for li in ul.find_elements(By.TAG_NAME,"li")]

# --- II. Lấy dữ liệu chi tiết từng họa sĩ ---
data = []
for link in all_links[:MAX_PAINTERS]:   # Chỉ lấy tối đa MAX_PAINTERS họa sĩ
    driver.get(link)                    # Mở trang cá nhân của họa sĩ
    time.sleep(2)                       # Chờ 2 giây để trang load
    
    # Lấy tên họa sĩ từ thẻ <h1>
    name = driver.find_element(By.TAG_NAME,"h1").text
    
    # Lấy ngày sinh (nếu có)
    birth = extract_date(safe_find("//th[text()='Born']/following-sibling::td"))
    
    # Lấy ngày mất (nếu có)
    death = extract_date(safe_find("//th[text()='Died']/following-sibling::td"))
    
    # Lấy quốc tịch (nếu có), thay \n bằng dấu phẩy để gọn gàng
    nationality = safe_find("//th[text()='Nationality']/following-sibling::td").replace("\n",", ").strip()
    
    # Thêm dữ liệu vào danh sách
    data.append({"name":name,"birth":birth,"death":death,"nationality":nationality})

# Đóng trình duyệt sau khi hoàn tất
driver.quit()

# --- III. Xuất dữ liệu ra file Excel ---
df = pd.DataFrame(data)
excel_name = r"C:\Users\Binh An\OneDrive\Máy tính\CODER\.vscode\Y3\MNM\osds-ht1b-an\02-Thu thập dữ liệu với Selenium\Selenium\Project 1\Painters.xlsx"
print(df)  # In ra màn hình để kiểm tra
df.to_excel(excel_name, index=False)  # Xuất ra file Excel theo đường dẫn đầy đủ
print(f"[THÀNH CÔNG] Đã lưu {excel_name}")  # Thông báo thành công