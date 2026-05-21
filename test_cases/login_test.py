import pytest
from selenium import webdriver
from base_pages.login_page import LoginPage


@pytest.fixture()
def driver():
    driver = webdriver.Chrome()
    driver.maximize_window()
    driver.implicitly_wait(10)

    yield driver

    driver.quit()


def test_login(driver):

    login_page = LoginPage(driver)

    # Open Website
    login_page.open_page("https://trytestingthis.netlify.app/")

    # Enter Credentials
    login_page.enter_username("test")
    login_page.enter_password("test")

    # Click Login
    login_page.click_login()

    # Validation
    assert "Successful" in driver.page_source

    # Screenshot
    driver.save_screenshot("./screenshots/successful_login.png")