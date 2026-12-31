from pages.Login_Page import LoginPage
from pages.Dashboard_Page import DashboardPage
import pytest
from config.settings import BASE_URL
from api.base_client import APIBaseClient
from config.settings import API_BASE_URL
from api.user_api import UserAPI
from database.db_helper import DBHelper

@pytest.fixture
def login_page(page):
    return LoginPage(page)

@pytest.fixture
def dashboard_page(page):
    return DashboardPage(page)

@pytest.fixture(scope='session')
def base_url():
    return BASE_URL

@pytest.fixture
def api_client():
    client = APIBaseClient(API_BASE_URL)

    yield client

    client.close()

@pytest.fixture
def user_api(api_client):
    return UserAPI(api_client)

@pytest.fixture
def db_helper():
    db = DBHelper()
    db.connect()

    yield db

    db.close()
