import pytest
from selenium import webdriver
from .urls import Urls


@pytest.fixture(
    # scope="session"
)
def driver_chrome():
    chrome = webdriver.Chrome()
    chrome.maximize_window()
    chrome.get(Urls.url_base)
    yield chrome
    chrome.quit()


@pytest.fixture(
    # scope="session"
)
def driver_firefox():
    firefox = webdriver.Firefox()
    firefox.maximize_window()
    firefox.get(Urls.url_base)
    yield firefox
    firefox.quit()


@pytest.fixture(params=["chrome", "firefox"])
def driver(request):
    global browser
    if request.param == "chrome":
        browser = webdriver.Chrome()
    elif request.param == "firefox":
        browser = webdriver.Firefox()

    browser.maximize_window()
    browser.get(Urls.url_base)
    yield browser
    browser.quit()
