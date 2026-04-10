class SecurePage:
    def __init__(self, page):
        self.page = page
        self.heading = page.locator("h2")
        self.logout_button = page.get_by_role("link", name="Logout")

    def get_title_text(self):
        return self.heading.inner_text()

    def logout(self):
        self.logout_button.click()
        return self