import re
import pytest
from playwright.sync_api import expect
from pages.secure_page import SecurePage
from config import VALID_USER, VALID_PASSWORD

def test_successful_login(login_page):
    login_page.login(VALID_USER, VALID_PASSWORD)
    expect(login_page.page).to_have_url(re.compile("/secure"))

def test_failed_login(login_page):
    login_page.login("tom", "SecretPassword!")
    expect(login_page.flash_message).to_contain_text("Your username is invalid!")

def test_secure_page_title(login_page):
    login_page.login("tomsmith", "SuperSecretPassword!")
    secure_page = SecurePage(login_page.page)
    expect(secure_page.heading).to_contain_text("Secure Area")

def test_logout(login_page):
    login_page.login("tomsmith", "SuperSecretPassword!")
    secure_page = SecurePage(login_page.page)
    secure_page.logout()
    expect(login_page.page).to_have_url(re.compile(r"/login"))

@pytest.mark.parametrize("username, password, expected_url",
        [("tomsmith", "SuperSecretPassword!", "/secure"),
        ("wronguser", "wrongpass", "/login")])
def test_login_with_parametrize(login_page, username, password, expected_url):
    login_page.login(username, password)
    expect(login_page.page).to_have_url(re.compile(expected_url))