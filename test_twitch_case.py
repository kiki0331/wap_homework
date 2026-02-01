import pytest
import json
from appium import webdriver
from appium.options.android import UiAutomator2Options
from test_ui_step import run_twitch_flow
with open("xpath.json", "r", encoding="utf-8") as file:
    data = json.load(file)
with open("config.json", "r", encoding="utf-8") as file:
    capabilities = json.load(file)['capabilities']

@pytest.fixture(scope="module")
def shared_driver():
    appium_server_url = 'http://localhost:4723'
    driver = webdriver.Remote(
        appium_server_url, 
        options=UiAutomator2Options().load_capabilities(capabilities)
    )
    yield driver 
    driver.quit()

test_params = [
    ("StarCraft II", "StarCraft%20II")
]

@pytest.mark.parametrize("search_term, url_term", test_params)
def test_twitch_ui_workflow(shared_driver, search_term, url_term):
    run_twitch_flow(shared_driver, data, search_term, url_term)