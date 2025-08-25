import pytest
from pageObjects.LoginPage import LoginPage
from pageObjects.AdminUsersPage import AdminUsersPage
from utilities.customLogger import LogGen

logger = LogGen.loggen()

class Test_003_SearchCustomer:
    username = "Admin"
    password = "admin123"

    def test_searchCustomer(self, setup):
        driver = setup
        lp = LoginPage(driver)
        lp.open()
        lp.login(self.username, self.password)

        admin = AdminUsersPage(driver)
        admin.open()

        # Search for Admin user that always exists
        assert admin.search_by_username("Admin") is True
        logger.info("Search existing username 'Admin' success")
