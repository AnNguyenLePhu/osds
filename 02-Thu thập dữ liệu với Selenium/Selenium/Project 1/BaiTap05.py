from selenium import webdriver
from selenium.webdriver.common.by import By
import time, re, pandas as pd

## Lấy thông tin cơ bản từ InfoBox: tên, ngày sinh, ngày mất, quốc tịch.
# Regex chuẩn cho ngày tháng: dạng "12 March 1863"
DATE_PATTERN = r'[0-9]{1,2}\s+[A-Za-z]+\s+[0-9]{4}'   # Biểu thức chính quy để nhận diện ngày tháng

# Hàm tiện ích để lấy text từ InfoBox trên Wikipedia
def get_info(xpath, is_date=False):
    """
    Truy cập phần tử theo XPATH trong bảng InfoBox.
    Nếu is_date=True thì sẽ cố gắng trích xuất ngày tháng theo regex DATE_PATTERN.
    Nếu không, trả về text đã được làm sạch (thay \n bằng dấu phẩy).
    """
    try:
        # Tìm phần tử theo XPath và lấy nội dung text
        text = driver.find_element(By.XPATH, xpath).text

        # Nếu dữ liệu là ngày tháng thì dùng regex để trích xuất
        if is_date:
            match = re.search(DATE_PATTERN, text)   # Tìm chuỗi khớp với DATE_PATTERN
            return match.group(0) if match else "" # Nếu có thì trả về, nếu không thì trả về chuỗi rỗng

        # Nếu không phải ngày tháng thì làm sạch text:
        # Thay ký tự xuống dòng '\n' bằng dấu phẩy ', '
        # Loại bỏ khoảng trắng thừa ở đầu/cuối bằng strip()
        return text.replace('\n', ', ').strip()

    except:
        # Nếu không tìm thấy phần tử hoặc có lỗi thì trả về chuỗi rỗng
        return ""

# Khởi tạo webdriver
driver = webdriver.Chrome()  # Mở trình duyệt Chrome
driver.get("https://en.wikipedia.org/wiki/Edvard_Munch")  # Truy cập trang Wikipedia của Edvard Munch
time.sleep(2)  # Chờ 2 giây để trang load xong

# Lấy dữ liệu từ InfoBox
painter = {
    "name": driver.find_element(By.TAG_NAME, "h1").text,  # Lấy tên họa sĩ từ thẻ <h1>
    "birth": get_info("//th[text()='Born']/following-sibling::td", is_date=True),  # Ngày sinh
    "death": get_info("//th[text()='Died']/following-sibling::td", is_date=True),  # Ngày mất
    "nationality": get_info("//th[text()='Nationality']/following-sibling::td")    # Quốc tịch
}

# Tạo DataFrame từ dữ liệu
df = pd.DataFrame([painter])  # Chuyển dict thành DataFrame (một bảng dữ liệu)
print(df)  # In ra để kiểm tra

# Đóng trình duyệt
driver.quit()  # Đóng Chrome và kết thúc chương trình