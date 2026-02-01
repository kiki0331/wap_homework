import allure
from ui_function import (
    click_element, send_key, scroll_page, 
    element_screenshot, wait_element, wait_video_playing, wait_url_contains
)

@allure.step("Execute Twitch search and playback workflow: {search_keyword}")
def run_twitch_flow(driver, data, search_keyword, url_keyword):
    # go to twitch
    driver.get("https://m.twitch.tv/")
    # close the pop button
    click_element(driver, data['close_button'], "close_button")
    # open the search bar
    click_element(driver, data['search_button'], "search Button")
    click_element(driver, data['input_button'], "input_button")
    # search keyword
    click_element(driver, data['input_button'], "input_button")
    send_key(driver, data['input_button'], "search_input", search_keyword)
    # select game name
    click_element(driver, data['title1_button'], "select_game")
    # check url
    wait_url_contains(driver, url_keyword)
    # check search result
    wait_element(driver, data['streamer_button'], "streamer_button")
    # scroll 2 times
    scroll_page(driver, 500)
    wait_element(driver, data['last_video'], "last_video")
    scroll_page(driver, -500)
    # select first streamer
    click_element(driver, data['streamer_button'], "streamer_button")
    # get rhe screenshot when the video play
    wait_video_playing(driver, timeout=30) 
    element_screenshot(driver, screenshot_name=f"screenshot_{search_keyword}.png")