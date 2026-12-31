import pytest

from playwright.sync_api import expect

@pytest.mark.smoke
@pytest.mark.ui
def test_valid_login(login_page,base_url,dashboard_page):

    login_page.open_login_page(base_url)
    login_page.login("student","Password123")
    dashboard_page.verify_dashboard_loaded()