
from utils.driver_factory import create_driver
from pages.home_page import HomePage
from pages.careers_page import CareersPage

def test_careers():
    driver = create_driver() 
    home = HomePage(driver)
    careers = CareersPage(driver)
    

    home.load()
    assert "Insider" in driver.title

    home.go_to_careers()
    assert "Careers" in driver.title

    assert careers.all_blocks_visible(), "Error: One of the blocks on the Careers page is not visible"

    driver.quit()
