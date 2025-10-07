from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
import time

# Set up Chrome options
options = Options()
options.add_argument("--headless")  # Run Chrome in headless mode (no GUI)
options.add_argument("--no-sandbox")  # Bypass OS security model
options.add_argument("--disable-dev-shm-usage")  # Overcome limited resource problems

# Initialize the Chrome driver with webdriver_manager
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)

# Open Google
driver.get("https://www.google.com")
print("Page title:", driver.title)

# Find the search box, type query, and submit
search = driver.find_element(By.NAME, "q")
search.send_keys("Python Selenium tutorial")
search.send_keys(Keys.RETURN)

# Wait for results to load
time.sleep(2)

# Find result titles and print top 5
results = driver.find_elements(By.CSS_SELECTOR, "h3")
for i, r in enumerate(results[:5]):
    print(f"{i+1}. {r.text}")

# Close the browser
driver.quit()

