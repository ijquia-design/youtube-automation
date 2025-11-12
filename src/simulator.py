
import time
import random
import logging
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

class YouTubeInteractionSimulator:
    """
    A class to simulate user interactions on YouTube, such as viewing, liking, and commenting on videos.
    """
    LIKE_BUTTON_SELECTOR = "button[aria-label*='Me gusta']"
    COMMENT_BOX_SELECTOR = "ytd-comment-simplebox-renderer #placeholder-area"
    SUBMIT_BUTTON_SELECTOR = "ytd-button-renderer#submit-button"
    COMMENTS_SECTION_SELECTOR = "ytd-comments#comments"


    def __init__(self, driver_path: str = None):
        """
        Initializes the YouTubeInteractionSimulator.
        Args:
            driver_path (str, optional): The path to the webdriver executable. Defaults to None.
        """
        self.driver = webdriver.Chrome(executable_path=driver_path) if driver_path else webdriver.Chrome()
        self.wait = WebDriverWait(self.driver, 10)

    def _handle_consent(self):
        """
        Handles the YouTube consent dialog.
        """
        try:
            consent_button = self.wait.until(
                EC.element_to_be_clickable((By.CSS_SELECTOR, "button[aria-label*='Aceptar todo']"))
            )
            consent_button.click()
            logging.info("Consent dialog handled.")
        except Exception:
            logging.info("No consent dialog found.")

    def simulate_view(self, video_url: str, min_watch_time: int = 30, max_watch_time: int = 60) -> bool:
        """
        Simulates viewing a YouTube video for a random duration.
        Args:
            video_url (str): The URL of the YouTube video.
            min_watch_time (int, optional): The minimum watch time in seconds. Defaults to 30.
            max_watch_time (int, optional): The maximum watch time in seconds. Defaults to 60.
        Returns:
            bool: True if the view was simulated successfully, False otherwise.
        """
        try:
            logging.info(f"Navigating to video: {video_url}")
            self.driver.get(video_url)
            self._handle_consent()
            watch_time = random.randint(min_watch_time, max_watch_time)
            logging.info(f"Simulating watch time of {watch_time} seconds.")
            time.sleep(watch_time)
            logging.info("View simulated successfully.")
            return True
        except Exception as e:
            logging.error(f"Error in view simulation: {e}")
            return False

    def simulate_like(self) -> bool:
        """
        Simulates liking a YouTube video.
        Returns:
            bool: True if the like was simulated successfully, False otherwise.
        """
        try:
            like_button = self.wait.until(
                EC.element_to_be_clickable((By.CSS_SELECTOR, self.LIKE_BUTTON_SELECTOR))
            )
            if "style-default-active" not in like_button.get_attribute("class"):
                like_button.click()
                logging.info("Like simulated successfully.")
            else:
                logging.info("Video already liked.")
            return True
        except Exception as e:
            logging.error(f"Error simulating like: {e}")
            return False

    def simulate_comment(self, comment_text: str) -> bool:
        """
        Simulates commenting on a YouTube video.
        Args:
            comment_text (str): The text of the comment.
        Returns:
            bool: True if the comment was simulated successfully, False otherwise.
        """
        try:
            comments_section = self.driver.find_element(By.CSS_SELECTOR, self.COMMENTS_SECTION_SELECTOR)
            self.driver.execute_script("arguments[0].scrollIntoView();", comments_section)
            time.sleep(2)
            comment_box = self.wait.until(
                EC.element_to_be_clickable((By.CSS_SELECTOR, self.COMMENT_BOX_SELECTOR))
            )
            comment_box.click()
            
            editable_div = self.wait.until(
                EC.element_to_be_clickable((By.CSS_SELECTOR, "div#contenteditable-root"))
            )
            editable_div.send_keys(comment_text)

            submit_button = self.wait.until(
                EC.element_to_be_clickable((By.CSS_SELECTOR, self.SUBMIT_BUTTON_SELECTOR))
            )
            submit_button.click()
            logging.info(f"Comment simulated: '{comment_text}'")
            return True
        except Exception as e:
            logging.error(f"Error simulating comment: {e}")
            return False

    def quit(self):
        """
        Quits the webdriver.
        """
        self.driver.quit()
