from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from .base import WebPage
from .elements import TrackList
from .locators import DiscoverPageLocators


class DiscoverPage(WebPage):
    URL = "https://bandcamp.com/discover"

    def open(self):
        self._driver.get(self.URL)
        return self

    def play_pause(self):
        self._wait.until(
            EC.element_to_be_clickable(DiscoverPageLocators.PLAY_BUTTON)
        ).click()

    def load_more(self):
        try:
            self._wait.until(
                EC.element_to_be_clickable(DiscoverPageLocators.LOAD_MORE_BUTTON)
            ).click()
        except Exception:
            pass  # no more tracks available

    def tracks(self):
        return TrackList(self._driver, self._driver).all_tracks()
