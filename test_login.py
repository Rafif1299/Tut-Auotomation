import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


driver = webdriver.Chrome()

try:
    # ==========================================
    # TEST CASE 1: Username Benar dan Password Benar
    # ==========================================
    print("Menjalankan Test Case 1...")
    
    # Feature: Login Functionality
    # Scenario: Successful login with valid credentials
    driver.get("https://the-internet.herokuapp.com/login")

    # Clear field sebelum mengetik untuk memastikan tidak ada teks tersisa
    driver.find_element(By.ID, "username").clear()
    driver.find_element(By.ID, "username").send_keys("tomsmith")

    driver.find_element(By.ID, "password").clear()
    driver.find_element(By.ID, "password").send_keys("SuperSecretPassword!")

    driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()

    # Naikkan waktu tunggu jadi 10 detik
    success_msg = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.ID, "flash"))
    ).text
    assert "You logged into a secure area!" in success_msg
    print("✅ Test Case 1 Berhasil: Login sukses dengan kredensial benar.\n")

    # Logout untuk reset sesi
    driver.find_element(By.CSS_SELECTOR, "a.button.secondary.radius").click()
    
    # Beri jeda 2 detik agar browser bisa "bernapas" dan menyelesaikan loading logout
    time.sleep(2)


    # ==========================================
    # TEST CASE 2: Username Benar dan Password Salah
    # ==========================================
    print("Menjalankan Test Case 2...")
    
    # Feature: Login Functionality
    # Scenario: Failed login with invalid password
    driver.get("https://the-internet.herokuapp.com/login")

    # Pastikan form kosong sebelum diketik
    driver.find_element(By.ID, "username").clear()
    driver.find_element(By.ID, "username").send_keys("tomsmith")

    driver.find_element(By.ID, "password").clear()
    driver.find_element(By.ID, "password").send_keys("PasswordSalah123")

    driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()

    # Naikkan waktu tunggu jadi 10 detik
    error_msg = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.ID, "flash"))
    ).text
    assert "Your password is invalid!" in error_msg
    print("✅ Test Case 2 Berhasil: Muncul error saat password salah.")

finally:
    driver.quit()