# OrangeHRM Selenium PyTest Suite

Same structure and naming as your nopCommerce project.

## Structure
```
OrangeHRM_Test_Suite/
├── testCases/
│   ├── test_login.py
│   ├── test_addCustomer.py
│   ├── test_searchCustomer.py
│   └── test_editCustomer.py
├── pageObjects/
│   ├── LoginPage.py
│   └── AdminUsersPage.py
├── utilities/
│   └── customLogger.py
├── conftest.py
├── requirements.txt
└── pytest.ini
```

## Setup
```bash
pip install -r requirements.txt
pytest
```

By default, an HTML report will be created at `Reports/report.html`.
