"""III. Yêu Cầu Phân Tích Dữ Liệu (Query/Truy Vấn)
    Sau khi dữ liệu được thu thập, tạo và thực thi ít nhất 15 câu lệnh SQL (queries) để khảo sát chất lượng và nội dung dữ liệu.

    Nhóm 1: Kiểm Tra Chất Lượng Dữ Liệu (Bắt buộc)
        Kiểm tra trùng lặp (Duplicate Check): Kiểm tra và hiển thị tất cả các bản ghi có sự trùng lặp dựa trên trường product_url hoặc product_name.

        Kiểm tra dữ liệu thiếu (Missing Data): Đếm số lượng sản phẩm không có thông tin Giá bán (price là NULL hoặc 0).

        Kiểm tra giá: Tìm và hiển thị các sản phẩm có Giá bán lớn hơn Giá gốc/Giá niêm yết (logic bất thường).

        Kiểm tra định dạng: Liệt kê các unit (đơn vị tính) duy nhất để kiểm tra sự nhất quán trong dữ liệu.

        Tổng số lượng bản ghi: Đếm tổng số sản phẩm đã được cào.

    Nhóm 2: Khảo sát và Phân Tích (Bổ sung)
        Sản phẩm có giảm giá: Hiển thị 10 sản phẩm có mức giá giảm (chênh lệch giữa original_price và price) lớn nhất.

        Sản phẩm đắt nhất: Tìm và hiển thị sản phẩm có giá bán cao nhất.

        Thống kê theo đơn vị: Đếm số lượng sản phẩm theo từng Đơn vị tính (unit).

        Sản phẩm cụ thể: Tìm kiếm và hiển thị tất cả thông tin của các sản phẩm có tên chứa từ khóa "Vitamin C".

        Lọc theo giá: Liệt kê các sản phẩm có giá bán nằm trong khoảng từ 100.000 VNĐ đến 200.000 VNĐ.

    Nhóm 3: Các Truy vấn Nâng cao (Tùy chọn)
        Sắp xếp: Sắp xếp tất cả sản phẩm theo Giá bán từ thấp đến cao.

        Phần trăm giảm giá: Tính phần trăm giảm giá cho mỗi sản phẩm và hiển thị 5 sản phẩm có phần trăm giảm giá cao nhất (Yêu cầu tính toán trong query hoặc sau khi lấy data).

        Xóa bản ghi trùng lặp: Viết câu lệnh SQL để xóa các bản ghi bị trùng lặp, chỉ giữ lại một bản ghi (sử dụng Subquery hoặc Common Table Expression - CTE).

        Phân tích nhóm giá: Đếm số lượng sản phẩm trong từng nhóm giá (ví dụ: dưới 50k, 50k-100k, trên 100k).

        URL không hợp lệ: Liệt kê các bản ghi mà trường product_url bị NULL hoặc rỗng.
"""

import sqlite3
import pandas as pd

# Kết nối tới SQLite DB (file đã được tạo từ bước cào dữ liệu)
DB_FILE = "C:/Users/Binh An/OneDrive/Máy tính/CODER/.vscode/Y3/MNM/osds-ht1b-an/03-Cơ sở dữ liệu nhúng SQLite/Long_Chau_Data.db"
conn = sqlite3.connect(DB_FILE)

# Hàm tiện ích: chạy query SQL và trả về kết quả dưới dạng DataFrame (dễ đọc hơn)
def run_query(sql):
    return pd.read_sql_query(sql, conn)

# -------------------------------
# Nhóm 1: Kiểm tra chất lượng dữ liệu
# -------------------------------
print("\n========== Nhóm 1: Kiểm tra chất lượng dữ liệu ==========")

# 1. Kiểm tra trùng lặp theo product_url
print("\n1. Trùng lặp theo product_url:")
print(run_query("""
SELECT product_url, COUNT(*) AS cnt
FROM products
GROUP BY product_url
HAVING cnt > 1;
"""))

# 2. Kiểm tra trùng lặp theo product_name
print("\n2. Trùng lặp theo product_name:")
print(run_query("""
SELECT product_name, COUNT(*) AS cnt
FROM products
GROUP BY product_name
HAVING cnt > 1;
"""))

# 3. Đếm số sản phẩm thiếu giá (price NULL hoặc = 0)
print("\n3. Sản phẩm thiếu giá:")
print(run_query("""
SELECT COUNT(*) AS missing_price
FROM products
WHERE price IS NULL OR price = 0;
"""))

# 4. Kiểm tra logic bất thường: giá bán > giá gốc
print("\n4. Giá bán > Giá gốc:")
print(run_query("""
SELECT product_name, price, original_price
FROM products
WHERE price > original_price AND original_price > 0;
"""))

# 5. Liệt kê các đơn vị tính duy nhất
print("\n5. Các đơn vị tính duy nhất:")
print(run_query("SELECT DISTINCT unit FROM products;"))

# 6. Tổng số sản phẩm đã cào
print("\n6. Tổng số sản phẩm:")
print(run_query("SELECT COUNT(*) AS total_products FROM products;"))

# -------------------------------
# Nhóm 2: Khảo sát và phân tích
# -------------------------------
print("\n========== Nhóm 2: Khảo sát và phân tích ==========")

# 7. Top 10 sản phẩm giảm giá nhiều nhất (chênh lệch giữa original_price và price)
print("\n7. Top 10 sản phẩm giảm giá nhiều nhất:")
print(run_query("""
SELECT product_name, original_price, price,
       (original_price - price) AS discount_amount
FROM products
WHERE original_price > price
ORDER BY discount_amount DESC
LIMIT 10;
"""))

# 8. Sản phẩm đắt nhất
print("\n8. Sản phẩm đắt nhất:")
print(run_query("""
SELECT product_name, price
FROM products
ORDER BY price DESC
LIMIT 1;
"""))

# 9. Thống kê số lượng sản phẩm theo đơn vị tính
print("\n9. Thống kê theo đơn vị tính:")
print(run_query("""
SELECT unit, COUNT(*) AS count_unit
FROM products
GROUP BY unit;
"""))

# 10. Tìm sản phẩm có tên chứa "Vitamin C"
print("\n10. Sản phẩm chứa 'Vitamin C':")
print(run_query("SELECT * FROM products WHERE product_name LIKE '%Vitamin C%';"))

# 11. Lọc sản phẩm có giá từ 100k đến 200k
print("\n11. Sản phẩm giá từ 100k đến 200k:")
print(run_query("""
SELECT product_name, price
FROM products
WHERE price BETWEEN 100000 AND 200000;
"""))

# -------------------------------
# Nhóm 3: Truy vấn nâng cao
# -------------------------------
print("\n========== Nhóm 3: Truy vấn nâng cao ==========")

# 12. Sắp xếp sản phẩm theo giá bán tăng dần
print("\n12. Sắp xếp theo giá bán tăng dần:")
print(run_query("SELECT product_name, price FROM products ORDER BY price ASC;"))

# 13. Tính % giảm giá và lấy top 5 sản phẩm giảm giá nhiều nhất
print("\n13. Top 5 sản phẩm giảm giá % nhiều nhất:")
print(run_query("""
SELECT product_name, price, original_price,
       ROUND(((original_price - price) * 100.0 / original_price), 2) AS discount_percent
FROM products
WHERE original_price > 0 AND price < original_price
ORDER BY discount_percent DESC
LIMIT 5;
"""))

# 14. Phân tích nhóm giá (dưới 50k, 50k-100k, trên 100k)
print("\n14. Phân tích nhóm giá:")
print(run_query("""
SELECT CASE
         WHEN price < 50000 THEN 'Dưới 50k'
         WHEN price BETWEEN 50000 AND 100000 THEN '50k-100k'
         ELSE 'Trên 100k'
       END AS price_group,
       COUNT(*) AS count_group
FROM products
GROUP BY price_group;
"""))

# 15. Liệt kê các bản ghi có URL không hợp lệ (NULL hoặc rỗng)
print("\n15. URL không hợp lệ:")
print(run_query("SELECT * FROM products WHERE product_url IS NULL OR product_url = '';"))

# Đóng kết nối sau khi chạy xong
conn.close()