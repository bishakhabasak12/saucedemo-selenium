import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.checkout_page import CheckoutPage

@pytest.fixture
def logged_in_driver():
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
    driver.implicitly_wait(5)
    LoginPage(driver).open()
    LoginPage(driver).login("standard_user", "secret_sauce")
    yield driver
    driver.quit()

def test_add_item_to_cart(logged_in_driver):
    inv = InventoryPage(logged_in_driver)
    inv.add_first_item_to_cart()
    assert inv.get_cart_count() == "1"

def test_cart_has_item(logged_in_driver):
    inv = InventoryPage(logged_in_driver)
    inv.add_first_item_to_cart()
    inv.go_to_cart()
    assert "cart" in logged_in_driver.current_url

def test_checkout_complete(logged_in_driver):
    inv = InventoryPage(logged_in_driver)
    inv.add_first_item_to_cart()
    inv.go_to_cart()
    checkout = CheckoutPage(logged_in_driver)
    checkout.proceed_to_checkout()
    checkout.fill_details("Bishakha", "Basak", "560001")
    checkout.finish_order()
    assert "Thank you" in checkout.get_confirmation_message()

def test_item_price_displayed(logged_in_driver):
    inv = InventoryPage(logged_in_driver)
    inv.add_first_item_to_cart()
    inv.go_to_cart()
    checkout = CheckoutPage(logged_in_driver)
    checkout.proceed_to_checkout()
    checkout.fill_details("Bishakha", "Basak", "560001")
    assert "Item total" in checkout.get_item_total()

def test_checkout_without_item(logged_in_driver):
    inv = InventoryPage(logged_in_driver)
    inv.go_to_cart()
    assert "cart" in logged_in_driver.current_url