from pages.Base_Page import BasePage

class LoginPage(BasePage):

    def __init__(self,page):
        super().__init__(page)

        self.username = page.locator("#username")
        self.password = page.locator("#password")
        self.login_button = page.locator("#submit")

    def open_login_page(self,url):
        self.navigate(url)

    def login(self,username,password):
        self.enter_text(self.username,username)
        self.enter_text(self.password,password)
        self.click(self.login_button)

