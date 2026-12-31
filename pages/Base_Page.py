from playwright.sync_api import Page,expect,Locator

class BasePage:
    def __init__(self,page:Page):
        self.page=page

    def navigate(self,url:str):
        self.page.goto(url)

    def click(self, locator: Locator):

        locator.click()

    def enter_text(self, locator: Locator, text: str):

        locator.fill(text)

    def get_text(self, locator: Locator):

        return locator.inner_text()

    def is_visible(self, locator: Locator):

        return locator.is_visible()

    def verify_visible(self, locator: Locator):

        expect(locator).to_be_visible()

    def get_page_title(self):

        return self.page.title()

    def verify_url(self,url:str):
        expect(self.page).to_have_url(url)