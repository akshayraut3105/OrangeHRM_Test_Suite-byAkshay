from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class LoginPage:
    url = "https://opensource-demo.orangehrmlive.com/web/index.php/auth/login"
    USERNAME = (By.NAME, "username")
    PASSWORD = (By.NAME, "password")
    LOGIN_BTN = (By.CSS_SELECTOR, "button[type='submit']")
    DASHBOARD_BREADCRUMB = (By.CSS_SELECTOR, "span.oxd-topbar-header-breadcrumb > h6")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 15)

    def open(self):
        self.driver.get(self.url)

    def login(self, username, password):
        self.wait.until(EC.visibility_of_element_located(self.USERNAME)).send_keys(username)
        self.driver.find_element(*self.PASSWORD).send_keys(password)
        self.driver.find_element(*self.LOGIN_BTN).click()
        # Wait for dashboard
        self.wait.until(EC.presence_of_element_located(self.DASHBOARD_BREADCRUMB))
        return True
