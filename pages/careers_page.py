from selenium.webdriver.common.by import By
from pages.base_page import BasePage
import time

class CareersPage(BasePage):
    

    TEAMS = (By.LINK_TEXT, "See all teams")
    LOCATIONS = (By.ID, "career-our-location")
    LIFE = (By.XPATH, "//h2[text()='Life at Insider']")


    def all_blocks_visible(self):
        for block in [self.TEAMS, self.LOCATIONS, self.LIFE]:
                self.scroll_into_view(block)
                time.sleep(5)
                if not self.is_visible(block):
                    print(f"{block} is disabled")
                    return False
        return True



