# BÁO CÁO BÀI TẬP KIỂM THỬ TỰ ĐỘNG BẰNG SELENIUM

## 1. Thông tin tổng quan
* **Công cụ kiểm thử**: Selenium WebDriver (Chạy ẩn danh - Headless trên GitHub Codespaces).
* **Ngôn ngữ lập trình**: Python 3
* **Website kiểm thử**: [Demoblaze](https://demoblaze.com) (Trang web thực hành thương mại điện tử).

---

## 2. Danh sách kịch bản kiểm thử tự động (Test Cases)

### 🔐 Test Case 1: Kiểm tra tính năng truy cập Trang chủ
* **Các bước thực hiện**: 
  1. Điều hướng trình duyệt đến trang `https://demoblaze.com`.
  2. Chờ hệ thống tải đầy đủ danh sách sản phẩm.
* **Kết quả mong đợi**: Giao diện trang chủ hiển thị thành công, đầy đủ các danh mục hàng hóa.
* **Hình ảnh chứng minh**:
  ![Trang chủ](1_trang_chu_success.png)

### 🔍 Test Case 2: Kiểm tra tính năng Xem chi tiết sản phẩm
* **Các bước thực hiện**:
  1. Tại trang chủ, tìm đến sản phẩm có tên là "Samsung galaxy s6".
  2. Thực hiện click chuột vào liên kết của sản phẩm.
* **Kết quả mong đợi**: Hệ thống chuyển hướng thành công sang trang chi tiết của sản phẩm Samsung galaxy s6.
* **Hình ảnh chứng minh**:
  ![Chi tiết sản phẩm](2_chi_tiet_san_pham.png)

### 🛒 Test Case 3: Kiểm tra tính năng Thêm vào giỏ hàng
* **Các bước thực hiện**:
  1. Tại trang chi tiết sản phẩm, bấm vào nút "Add to cart".
  2. Bấm xác nhận OK trên hộp thoại thông báo (Alert) của hệ thống.
  3. Truy cập vào đường dẫn trang Giỏ hàng (`/cart.html`).
* **Kết quả mong đợi**: Sản phẩm Samsung galaxy s6 hiển thị chính xác trong danh sách giỏ hàng của người dùng.
* **Hình ảnh chứng minh**:
  ![Giỏ hàng](3_gio_hang_success.png)

---

## 3. Hướng dẫn chạy kiểm thử trên GitHub Codespaces
1. Cài đặt các thư viện cần thiết:
   ```bash
   pip install selenium webdriver-manager
   ```
2. Chạy tệp kiểm thử tự động bằng lệnh:
   ```bash
   python test_script.py
   ```
