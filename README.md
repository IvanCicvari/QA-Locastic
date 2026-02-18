 QA Automation – Registration Process Testing
 Project Overview

This project contains manual and automated tests for the user registration process of the test web application:

🔗 Test Application URL:
https://qa-test-web-app.vercel.app/index.html

The goal of this project is to demonstrate:

Functional testing skills

Automation testing using Playwright

Usage of Page Object Model (POM)

QA documentation and reporting practices

Tech Stack

Programming Language: Python 3.10+

Automation Framework: Playwright

Test Runner: Pytest

Design Pattern: Page Object Model (POM)

Browser: Chromium (default)

Reporting: Playwright HTML Report

Project Structure
.
├── pages/
│   ├── base_page.py
│   ├── registration_page.py
│   ├── login_page.py
│   └── reset_password_page.py
│
├── tests/
│   ├── test_registration.py
│   ├── test_login.py
│   └── test_reset_password.py
│
├── utils/
│   └── expect_helpers.py
│
├── test_data/
│   └── constants.py
│
├── reports/
│   └── playwright-report/
│
├── requirements.txt
├── pytest.ini
└── README.md

 Test Coverage
Manual Testing

Registration process

Login process

Reset password flow

Negative and edge cases

Responsive behavior (desktop / tablet / mobile)

🤖 Automated Testing

Registration success scenario

Required field validations

Checkbox validation (Terms & Conditions)

Visibility of UI elements

Navigation links

Reset password flow

🚀 Setup & Installation
1️⃣ Clone the Repository
git clone <your-github-repo-url>
cd <project-folder>

2️⃣ Create Virtual Environment (Optional but Recommended)
python -m venv venv
source venv/bin/activate   # macOS / Linux
venv\Scripts\activate      # Windows

3️⃣ Install Dependencies
pip install -r requirements.txt

4️⃣ Install Playwright Browsers
playwright install

▶️ Running Tests
Run All Tests
pytest

Run a Specific Test File
pytest tests/test_registration.py

Run Tests in Headed Mode
pytest --headed

Run Tests for Mobile / Tablet Viewport
pytest --browser chromium


(Viewport configuration is handled inside the tests)

📊 Test Reports

After test execution, Playwright generates an HTML report.

Open the Report
playwright show-report


📁 Report location:

reports/playwright-report/
