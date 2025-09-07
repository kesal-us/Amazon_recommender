import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager

def search_amazon(query: str) -> list:
    """
    Searches Amazon using a headless browser (Selenium) and scrapes the top results.
    """
    options = Options()
    options.add_argument("--headless")  # Run in headless mode
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36")

    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=options)

    products = []
    try:
        search_url = f"https://www.amazon.in/s?k={query.replace(' ', '+')}"
        driver.get(search_url)
        
        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, "[data-component-type='s-search-result']"))
        )

        product_elements = driver.find_elements(By.CSS_SELECTOR, "[data-component-type='s-search-result']")
        
        for element in product_elements[:5]:
            asin = element.get_attribute("data-asin")
            if not asin:
                continue
            try:
                title = element.find_element(By.CSS_SELECTOR, "h2 .a-link-normal").text
                price = element.find_element(By.CSS_SELECTOR, ".a-price-whole").text
                image = element.find_element(By.CSS_SELECTOR, ".s-image").get_attribute("src")
                link = element.find_element(By.CSS_SELECTOR, "h2 .a-link-normal").get_attribute("href")
                
                products.append({
                    "asin": asin,
                    "product_title": title,
                    "product_price": f"₹{price}",
                    "product_photo": image,
                    "product_url": link,
                })
            except Exception:
                continue
    
    except Exception as e:
        print(f"An error occurred during scraping: {e}")
    finally:
        driver.quit()

    print(f"Scraped {len(products)} products from Amazon.")
    return products