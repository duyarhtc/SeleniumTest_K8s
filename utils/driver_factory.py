import os
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options

def create_driver():
    # Environment variable  URL or  local Docker URL 
    selenium_hub_url = os.getenv(
        "SELENIUM_HUB_URL",
        "http://host.docker.internal:4444/wd/hub"  # Local Docker default
    )

    chrome_options = Options()
    chrome_options.add_argument("--headless=new")  
    chrome_options.add_argument("--disable-gpu")
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")
    chrome_options.add_argument("--remote-allow-origins=*")  # Chrome 111+ için
    chrome_options.add_argument("--window-size=1920,1080")

    # Remote WebDriver (Selenium 4+)
    driver = webdriver.Remote(
        command_executor=selenium_hub_url,
        options=chrome_options
   )

    return driver



