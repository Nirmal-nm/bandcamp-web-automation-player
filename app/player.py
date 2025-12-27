from selenium import webdriver
from selenium.webdriver.firefox.options import Options
from bandcamp.web.pages import DiscoverPage

# 🔹 Toggle this flag
MOCK_MODE = True


class BandcampPlayer:
    def __init__(self, headless=True):
        self.driver = None
        self.page = None
        self.headless = headless

    # ---------- INTERNAL ----------
    def _start_browser(self):
        if MOCK_MODE:
            # Do NOT start browser in mock mode
            return

        if self.driver is not None:
            return

        options = Options()
        if self.headless:
            options.add_argument("--headless")

        print("🔄 Starting browser...")
        self.driver = webdriver.Firefox(options=options)
        self.page = DiscoverPage(self.driver).open()

    # ---------- PUBLIC ACTIONS ----------
    def play_pause(self):
        if MOCK_MODE:
            print("▶ Playing track (mock)")
            return

        self._start_browser()
        self.page.play_pause()

    def load_more_tracks(self):
        if MOCK_MODE:
            print("➕ Loaded more tracks (mock)")
            return

        self._start_browser()
        self.page.load_more()

    def get_tracks(self):
        if MOCK_MODE:
            return [
                "Lo-Fi Beats – Chillhop",
                "Indie Rock – Bandcamp Weekly",
                "Electronic Vibes – Underground",
                "Jazz Nights – Smooth Sessions",
            ]

        self._start_browser()
        return self.page.tracks()

    def close(self):
        if self.driver:
            self.driver.quit()
