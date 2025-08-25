import pytest
from pageObjects.LoginPage import LoginPage
from utilities.customLogger import LogGen

logger = LogGen.loggen()

class Test_001_Login:
    username = "Admin"
    password = "admin123"

    def test_login(self, setup):
        driver = setup
        lp = LoginPage(driver)
        logger.info("Opening login page")
        lp.open()
        assert lp.login(self.username, self.password) is True
        logger.info("Login successful")
