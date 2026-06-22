import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager

# --- CẤU HÌNH ẨN DANH BẮT BUỘC TRÊN CODESPACES ---
chrome_options = Options()
chrome_options.add_argument("--headless") 
chrome_options.add_argument("--no-sandbox")
chrome_options.add_argument("--disable-dev-shm-usage")
chrome_options.add_argument("--window-size=1920,1080")

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=chrome_options)

try:
    # ----------------------------------------------------
    # TEST CASE 1: TRANG CHỦ
    # ----------------------------------------------------
    print("🚀 Dang chay Test Case 1: Vao trang chu Demoblaze...")
    driver.get("https://demoblaze.com")
    time.sleep(4)
    driver.save_screenshot("1_trang_chu_success.png")
    print("📸 Da luu anh: 1_trang_chu_success.png")

    # ----------------------------------------------------
    # TEST CASE 2: XEM CHI TIẾT SẢN PHẨM
    # ----------------------------------------------------
    print("🚀 Dang chay Test Case 2: Click chon xem san pham 'Samsung galaxy s6'...")
    samsung_link = driver.find_element(By.LINK_TEXT, "Samsung galaxy s6")
    samsung_link.click()
    time.sleep(4)
    driver.save_screenshot("2_chi_tiet_san_pham.png")
    print("📸 Da luu anh: 2_chi_tiet_san_pham.png")

    # ----------------------------------------------------
    # TEST CASE 3: THÊM SẢN PHẨM VÀO GIỎ HÀNG
    # ----------------------------------------------------
    print("🚀 Dang chay Test Case 3: Bam nut 'Add to cart'...")
    add_to_cart_btn = driver.find_element(By.LINK_TEXT, "Add to cart")
    add_to_cart_btn.click()
    time.sleep(3)
    
    try:
        alert = driver.switch_to.alert
        alert.accept()
        print("💡 Da tu dong bam OK tren thong bao!")
    except:
        print("⚠️ Khong tim thay hop thoai thong bao.")
        
    # ĐƯỜNG DẪN ĐÃ ĐƯỢC SỬA CHUẨN XÁC NẰM Ở ĐÂY:
    driver.get("https://demoblaze.com/cart.html")
    time.sleep(4)
    driver.save_screenshot("3_gio_hang_success.png")
    print("📸 Da luu anh: 3_gio_hang_success.png")

    print("\n✅ HOÀN THÀNH: Ca 3 Test Cases da chay thanh cong!")

finally:
    driver.quit()
