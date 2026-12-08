# SauceDemo E-commerce Test Automation

## Project Overview
This project is an automated testing framework developed to validate the functional workflows of the SauceDemo e-commerce application.

It uses Python, Selenium WebDriver, and Pytest to automate important user scenarios such as login, product listing, shopping cart operations, and checkout.

The project also includes test documentation and basic hands-on practice with Jira and Zephyr for test management.

## Tech Stack

- **Programming Language:** Python
- **Automation Tool:** Selenium WebDriver
- **Test Framework:** Pytest
- **Reporting Tool:** Allure Reports
- **Design Pattern:** Page Object Model (POM)
- **Test Management:** Jira
- **Test Case Management:** Zephyr
- **Browser:** Google Chrome
- **IDE:** Visual Studio Code

## Automation Features

- Automated login validation with valid and invalid credentials.
- Verification of locked-out user login.
- Product listing and sorting validation.
- Add products to the shopping cart.
- Verify cart items and remove products.
- Checkout form validation.
- Successful checkout verification.
- Allure test reporting.

## Test Coverage

| Module | Test Cases |
|---|---:|
| Login | 5 |
| Products | 3 |
| Cart | 3 |
| Checkout | 4 |
| **Total** | **15** |

## Jira and Zephyr – Test Management Practice

Basic hands-on practice was performed with Jira and Zephyr to understand how test management works in a software testing project.

### Jira
- Explored Jira project and issue management.
- Understood how Jira is used to track tasks, bugs, and testing-related activities.
- Explored issue details and workflow.

### Zephyr
- Explored test case creation and test case management.
- Understood how test cases are organized for test execution.
- Practised the basic test execution workflow.
- Explored how to execute test cases and update execution status, such as Pass or Fail.
- Understood how test execution results help track testing progress.

### Basic Test Execution Workflow

1. Create a test case with steps and expected results.
2. Add test cases to a test cycle or execution.
3. Execute each test case by following its steps.
4. Compare the actual result with the expected result.
5. Update the execution status as Pass or Fail.
6. Review execution results.

## Test Documentation

The `documents/` folder contains:

- Requirements Analysis Document (RAD)
- Test Scenarios
- Test Cases
- Execution Summary

## Framework Structure


Ecommerce-QA-Automation/
│
├── pages/
├── tests/
├── utilities/
├── documents/
├── screenshots/
├── conftest.py
├── pytest.ini
├── requirements.txt
└── README.md


## Setup and Installation

1. Clone the repository:


git clone <your-github-repository-url>


2. Navigate to the project directory:

cd Ecommerce-QA-Automation


3. Create a virtual environment:

python -m venv venv


4. Activate the virtual environment on Windows:


venv\Scripts\activate

5. Install dependencies:

pip install -r requirements.txt


## Running Automated Tests

Run all test cases:


python -m pytest -v


Generate Allure results:


python -m pytest --alluredir=reports/allure-results -v


Generate and open the Allure report:


allure serve reports/allure-results


Note: Allure CLI must be installed to generate and open the report.

## Test Execution Results

Latest automation execution:

- Total Test Cases: 15
- Passed: 15
- Failed: 0

All 15 automated test cases passed in the latest execution.


## Project Workflow

The diagram below illustrates the complete testing workflow of the SauceDemo automation framework.

![SauceDemo Test Automation Flowchart](screenshots/SauceDemo%20Test%20Automation%20Flowchart.png)


## Test Reports

The `screenshots/` folder contains screenshots of:

- Allure Overview
- Allure Behaviors
- Allure Graphs
- Pytest execution results

## Application Under Test

[SauceDemo](https://www.saucedemo.com/)


Note: This project was developed for learning and demonstrating web application test automation, test documentation, and basic test management practices.