from selenium.webdriver.common.by import By
from .base import WebComponent, Track
from .locators import DiscoverPageLocators


class TrackItem(WebComponent):
    """Represents a single track"""

    def get_track_info(self):
        album = self._parent.find_element(By.CLASS_NAME, "item-title").text
        artist = self._parent.find_element(By.CLASS_NAME, "item-artist").text
        genre = self._parent.find_element(By.CLASS_NAME, "item-genre").text
        url = self._parent.find_element(By.TAG_NAME, "a").get_attribute("href")

        return Track(album=album, artist=artist, genre=genre, url=url)


class TrackList(WebComponent):
    """Collection of tracks"""

    def all_tracks(self):
        elements = self._parent.find_elements(*DiscoverPageLocators.TRACK_ITEMS)
        return [TrackItem(el, self._driver).get_track_info() for el in elements]
