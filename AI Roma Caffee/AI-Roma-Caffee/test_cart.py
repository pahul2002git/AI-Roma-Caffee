from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
import time
import json

options = Options()
options.add_argument('--headless')
driver = webdriver.Chrome(options=options)

try:
    driver.get('http://127.0.0.1:5000/menu')
    time.sleep(1) # wait for load
    
    # Click the first 'Add to Cart' button
    btn = driver.find_element(By.CSS_SELECTOR, '.add-cart-btn')
    btn.click()
    
    # Read localStorage
    cart_json = driver.execute_script("return localStorage.getItem('airomacafe_cart');")
    cart = json.loads(cart_json)
    print("Cart after 1 click:", cart)
    
    # Read cart count
    count = driver.find_element(By.ID, 'nav-cart-count').text
    print("Cart count:", count)

finally:
    driver.quit()
