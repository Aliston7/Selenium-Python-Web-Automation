import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

@pytest.fixture
def driver():
    # 1. Setup the 'Briefcase' 💼
    chrome_options = Options()
    chrome_options.add_argument("--headless")
    
    # 2. Hire the 'Worker' 👤
    driver = webdriver.Chrome(options=chrome_options)
    
    # 3. Hand over the worker to the test
    yield driver
    
    # 4. Cleanup after the test is done 🧹
    driver.quit()