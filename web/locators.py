from selenium.webdriver.common.by import By


class DiscoverPageLocators:
    PLAY_BUTTON = (By.CSS_SELECTOR, "button.playpause")
    TRACK_ITEMS = (By.CSS_SELECTOR, "li.discover-item")
    LOAD_MORE_BUTTON = (By.CSS_SELECTOR, "button.load-more")
