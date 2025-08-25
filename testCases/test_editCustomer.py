import pytest
from pageObjects.LoginPage import LoginPage
from pageObjects.AdminUsersPage import AdminUsersPage
from utilities.customLogger import LogGen

logger = LogGen.loggen()

class Test_004_EditCustomer:
    username = "Admin"
    password = "admin123"

    def test_editCustomer(self, setup):
        driver = setup
        lp = LoginPage(driver)
        lp.open()
        lp.login(self.username, self.password)

        admin = AdminUsersPage(driver)
        admin.open()

        # Ensure there is at least one result by searching 'Admin'
        admin.search_by_username("Admin")
        assert admin.edit_first_result_toggle_status() is True
        logger.info("Edited first user (toggled status) successfully")
