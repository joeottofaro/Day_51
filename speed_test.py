from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.common.exceptions import NoSuchElementException, TimeoutException
from tenacity import retry, stop_after_attempt, wait_fixed, retry_if_exception_type

from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class InternetSpeedTest:
    def __init__(self):
        self.chrome_options = webdriver.ChromeOptions()
        self.chrome_options.add_experimental_option("detach", True)
        self.driver = webdriver.Chrome(options=self.chrome_options)
        self.down = None
        self.up = None

    def run_speedtest(self):
        self.driver.get("https://www.speedtest.net/")
        reject_button = WebDriverWait(self.driver, 5).until(
            EC.element_to_be_clickable((By.ID, "onetrust-reject-all-handler"))
        )
        reject_button.click()

        go_button = WebDriverWait(self.driver, 120).until(
            EC.element_to_be_clickable((By.XPATH, '// *[ @ id = "container"] / div[1] / div[3] / div / div / div / div[2] / div[2] / div / div[2] / a / span[4]'))
        )
        go_button.click()

        ad_button = WebDriverWait(self.driver, 120).until(
            EC.element_to_be_clickable((By.XPATH, '// *[ @ id = "container"] / div[1] / div[3] / div / div / div / div[2] / div[2] / div / div[4] / div / div[8] / div / div / div[2] / a'))
        )
        ad_button.click()

        download_speed = WebDriverWait(self.driver, 120).until(
            EC.element_to_be_clickable((By.XPATH, '//*[@id="container"]/div[1]/div[3]/div/div/div/div[2]/div[2]/div/div[4]/div/div[3]/div/div/div[2]/div[1]/div[1]/div/div[2]/span'))
        )
        self.down = download_speed.text

        upload_speed = WebDriverWait(self.driver, 120).until(
            EC.element_to_be_clickable((By.XPATH, '//*[@id="container"]/div[1]/div[3]/div/div/div/div[2]/div[2]/div/div[4]/div/div[3]/div/div/div[2]/div[1]/div[2]/div/div[2]/span'))
        )
        self.up = upload_speed.text




