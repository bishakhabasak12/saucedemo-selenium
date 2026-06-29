# SauceDemo — Selenium Test Suite

Automated UI test suite for SauceDemo built with Python + Selenium WebDriver.

## Test coverage
### Login module
- Valid login → redirects to inventory
- Invalid credentials → error message validation
- Locked-out user → correct error displayed

### Cart & Checkout module
- Add item → cart badge updates to 1
- Cart page loads after adding item
- Full happy-path: add → checkout → confirm order
- Order summary displays item total
- Edge case: navigating to cart with no items

## Tech stack
Python · Selenium WebDriver · pytest · Page Object Model · webdriver-manager

## How to run
pip install -r requirements.txt
pytest tests/ -v