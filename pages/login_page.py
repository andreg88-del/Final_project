from config import BASE_URL_UI


class LoginPage:
    def __init__(self, page):
        self.page = page
        self.url = f"{BASE_URL_UI}/login"
        self.username_field = page.get_by_label("Username")
        self.password_field = page.get_by_label("Password")
        self.submit_button = page.locator('button[type="submit"]')
        self.flash_message = page.locator("#flash")

    def open(self):
        self.page.goto(self.url)
        return self

    def login(self, username, password):
        self.username_field.fill(username)
        self.password_field.fill(password)
        self.submit_button.click()
        return self

    def get_flash_text(self):
        return self.flash_message.inner_text()