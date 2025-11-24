from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class HomePage(BasePage):

    URL = "https://useinsider.com/"
    TITILE= "Insider"

    COMPANY_MENU = (By.XPATH, "//a[contains(text(),'Company')]")
    CAREERS_MENU = (By.LINK_TEXT, "Careers")

    def load(self):
        super().load(self.URL,self.TITILE)
        self.close_cookie_banner()
        

    def go_to_careers(self):
        self.wait_and_click(self.COMPANY_MENU)
        self.wait_and_click(self.CAREERS_MENU)
        WebDriverWait(self.driver, 10).until(
        EC.title_contains("Careers")
        )

        print(self.driver.title)
