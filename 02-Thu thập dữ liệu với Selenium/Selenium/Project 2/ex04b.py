# Import các thư viện cần thiết
import time, getpass, pandas as pd
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.keys import Keys

# 1. Cấu hình Chrome
options = Options()                                # Tạo đối tượng cấu hình cho Chrome
options.add_argument("--disable-notifications")    # Tắt thông báo popup
driver = webdriver.Chrome(options=options)         # Khởi tạo trình duyệt Chrome với cấu hình trên
driver.maximize_window()                           # Phóng to cửa sổ trình duyệt

# 2. Đăng nhập Facebook
driver.get("https://www.facebook.com/")            
time.sleep(2)                                     

# Nhập email và mật khẩu
driver.find_element(By.ID, "email").send_keys(input("Nhập Email: "))   # Nhập email từ bàn phím
driver.find_element(By.ID, "pass").send_keys(getpass.getpass("Nhập Mật khẩu: ") + Keys.ENTER)  # Nhập mật khẩu (ẩn) và nhấn ENTER

print("Đang đăng nhập... Vui lòng đợi 10 giây.")
time.sleep(10)                                     

# 3. Cuộn trang để tải thêm bài viết
print("Đang cuộn trang...")
for _ in range(5):                                 
    driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")  # Cuộn xuống cuối trang
    time.sleep(4)                                  

# 4. Thu thập dữ liệu bài viết
print("Đang xử lý dữ liệu...")
posts = driver.find_elements(By.XPATH, "//div[contains(@class, 'x1lliihq')]")   # Tìm tất cả các khối bài viết theo XPATH
print(f"Tìm thấy {len(posts)} khối nội dung.")                                  # In ra số lượng bài viết tìm thấy

data = []                                           # Tạo danh sách rỗng để lưu dữ liệu
for post in posts:                                  # Duyệt qua từng bài viết
    try:
        # Lấy tên người đăng
        author = post.find_element(By.XPATH, ".//div[@data-ad-rendering-role='profile_name']").text
        if author:
            try:
                # Lấy nội dung text của bài viết
                content = post.find_element(By.XPATH, ".//*[@dir='auto'][contains(@style,'text-align: start')]").text
            except:
                content = "Không có nội dung text"   # Nếu không có nội dung thì gán mặc định
            # Lấy thống kê (like, share, comment)
            stats = [s.text for s in post.find_elements(By.XPATH, ".//div[contains(@class,'x1n2onr')]") if s.text]
            # Thêm dữ liệu vào danh sách
            data.append({'Người đăng': author, 'Nội dung': content, 'Thống kê': ", ".join(stats)})
            print(f"-> Đã lấy bài của: {author}")    # In ra tên người đã lấy dữ liệu
    except: 
        pass                                        # Nếu lỗi thì bỏ qua

# 5. Lưu dữ liệu ra file Excel
if data:
    df = pd.DataFrame(data)                         # Chuyển danh sách dữ liệu thành bảng DataFrame
    print("\n--- KẾT QUẢ ---\n", df.head())         # In ra 5 dòng đầu tiên
    excel_name = r"C:\Users\Binh An\OneDrive\Máy tính\CODER\.vscode\Y3\MNM\osds-ht1b-an\02-Thu thập dữ liệu với Selenium\Selenium\Project 2\Facebook_Data.xlsx"
    df.to_excel(excel_name, index=False)            # Xuất dữ liệu ra file Excel
    print(f"\n✅ Đã lưu thành công vào file: {excel_name}")
else:
    print("❌ Không thu thập được dữ liệu nào.")    # Nếu không có dữ liệu thì báo lỗi

# 6. Đóng trình duyệt
driver.quit()                                       # Đóng Chrome và kết thúc chương trình