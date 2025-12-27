from dataclasses import dataclass
from pprint import pformat
from selenium.webdriver.support.ui import WebDriverWait

MAX_WAIT_SECONDS = 10
DEFAULT_WINDOW_SIZE = (1920, 3000)


class WebPage:
    """Base class for all pages"""

    def __init__(self, driver):
        self._driver = driver
        self._driver.set_window_size(*DEFAULT_WINDOW_SIZE)
        self._driver.implicitly_wait(5)
        self._wait = WebDriverWait(driver, MAX_WAIT_SECONDS)


class WebComponent(WebPage):
    """Base class for page components"""

    def __init__(self, parent, driver):
        super().__init__(driver)
        self._parent = parent


@dataclass
class Track:
    album: str
    artist: str
    genre: str
    url: str

    def __str__(self):
        return pformat(self)
