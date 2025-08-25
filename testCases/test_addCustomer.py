import time, random, string
import pytest
from pageObjects.LoginPage import LoginPage
from pageObjects.AdminUsersPage import AdminUsersPage
from utilities.customLogger import LogGen

logger = LogGen.loggen()

def random_username(prefix="TestUser"):
    return prefix + "_" + ''.join(random.choices(string.ascii_lowercase + string.digits, k=5))

class Test_002_AddCustomer:
    username = "Admin"
    password = "admin123"

    def test_addCustomer(self, setup):
        driver = setup
        lp = LoginPage(driver)
        lp.open()
        lp.login(self.username, self.password)

        admin = AdminUsersPage(driver)
        admin.open()

        new_user = random_username()
        logger.info(f"Adding new system user: {new_user}")
        assert admin.add_user(username=new_user) is True
        # Verify via search
        assert admin.search_by_username(new_user) is True
        logger.info("User added and verified in search")
