import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class AdminUsersPage:
    MENU_ADMIN = (By.XPATH, "//span[normalize-space()='Admin']")
    ADD_BUTTON = (By.XPATH, "//button[normalize-space()='Add']")
    SAVE_BUTTON = (By.XPATH, "//button[normalize-space()='Save']")
    SEARCH_BUTTON = (By.XPATH, "//button[normalize-space()='Search']")
    RESET_BUTTON = (By.XPATH, "//button[normalize-space()='Reset']")

    # Search fields
    SEARCH_USERNAME = (By.XPATH, "//label[normalize-space()='Username']/../following-sibling::div//input")
    SEARCH_ROLE = (By.XPATH, "//label[normalize-space()='User Role']/../following-sibling::div")
    SEARCH_STATUS = (By.XPATH, "//label[normalize-space()='Status']/../following-sibling::div")

    # Table elements
    TABLE_ROWS = (By.XPATH, "//div[@class='oxd-table-body']/div")
    FIRST_EDIT = (By.XPATH, "(//i[contains(@class,'bi-pencil-fill')])[1]")

    # Add form fields
    ADD_ROLE = (By.XPATH, "//label[normalize-space()='User Role']/../following-sibling::div")
    ADD_STATUS = (By.XPATH, "//label[normalize-space()='Status']/../following-sibling::div")
    ADD_EMPLOYEE = (By.XPATH, "//label[normalize-space()='Employee Name']/../following-sibling::div//input")
    ADD_USERNAME = (By.XPATH, "//label[normalize-space()='Username']/../following-sibling::div//input")
    ADD_PASSWORD = (By.XPATH, "//label[normalize-space()='Password']/../following-sibling::div//input")
    ADD_CPASSWORD = (By.XPATH, "//label[normalize-space()='Confirm Password']/../following-sibling::div//input")

    # Common dropdown option (first in list)
    DROPDOWN_FIRST_OPTION = (By.XPATH, "//div[@role='listbox']//div[@role='option'][1]")

    TOAST = (By.XPATH, "//p[contains(@class,'oxd-text--toast-title') and contains(.,'Success')]")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 20)

    def open(self):
        self.wait.until(EC.element_to_be_clickable(self.MENU_ADMIN)).click()
        # Wait for header 'Admin'
        self.wait.until(EC.presence_of_element_located((By.XPATH, "//h6[normalize-space()='User Management']")))

    def add_user(self, username, password="Test@1234", employee_hint="a"):
        self.wait.until(EC.element_to_be_clickable(self.ADD_BUTTON)).click()
        # User Role
        self.wait.until(EC.element_to_be_clickable(self.ADD_ROLE)).click()
        self.wait.until(EC.element_to_be_clickable(self.DROPDOWN_FIRST_OPTION)).click()
        # Status
        self.driver.find_element(*self.ADD_STATUS).click()
        self.wait.until(EC.element_to_be_clickable(self.DROPDOWN_FIRST_OPTION)).click()
        # Employee Name (type hint and choose first)
        emp = self.driver.find_element(*self.ADD_EMPLOYEE)
        emp.clear()
        emp.send_keys(employee_hint)  # triggers suggestions
        self.wait.until(EC.element_to_be_clickable(self.DROPDOWN_FIRST_OPTION)).click()
        # Username & Password
        self.driver.find_element(*self.ADD_USERNAME).send_keys(username)
        self.driver.find_element(*self.ADD_PASSWORD).send_keys(password)
        self.driver.find_element(*self.ADD_CPASSWORD).send_keys(password)
        self.driver.find_element(*self.SAVE_BUTTON).click()
        # success toast
        self.wait.until(EC.visibility_of_element_located(self.TOAST))
        return True

    def search_by_username(self, username):
        # Clear filters
        self.wait.until(EC.element_to_be_clickable(self.RESET_BUTTON)).click()
        self.wait.until(EC.presence_of_element_located(self.SEARCH_USERNAME)).clear()
        self.driver.find_element(*self.SEARCH_USERNAME).send_keys(username)
        self.driver.find_element(*self.SEARCH_BUTTON).click()
        # Wait for table refresh
        self.wait.until(EC.presence_of_all_elements_located(self.TABLE_ROWS))
        rows = self.driver.find_elements(*self.TABLE_ROWS)
        return any(username in r.text for r in rows)

    def edit_first_result_toggle_status(self):
        # Open first row edit
        self.wait.until(EC.element_to_be_clickable(self.FIRST_EDIT)).click()
        # Toggle Status dropdown
        status_field = (By.XPATH, "//label[normalize-space()='Status']/../following-sibling::div")
        self.wait.until(EC.element_to_be_clickable(status_field)).click()
        self.wait.until(EC.element_to_be_clickable(self.DROPDOWN_FIRST_OPTION)).click()
        self.driver.find_element(*self.SAVE_BUTTON).click()
        self.wait.until(EC.visibility_of_element_located(self.TOAST))
        return True
