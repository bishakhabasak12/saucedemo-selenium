from selenium.webdriver.common.by import By

class InventoryPage:

    def __init__(self, driver):
        self.driver = driver

    def add_first_item_to_cart(self):
        self.driver.find_element(By.CSS_SELECTOR, ".btn_inventory").click()

    def go_to_cart(self):
        self.driver.find_element(By.CSS_SELECTOR, ".shopping_cart_link").click()

    def get_cart_count(self):
        return self.driver.find_element(By.CSS_SELECTOR, ".shopping_cart_badge").text