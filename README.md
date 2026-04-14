[![UI Regression Tests](https://github.com/Aliston7/Selenium-Python-Web-Automation/actions/workflows/tests.yml/badge.svg)](https://github.com/Aliston7/Selenium-Python-Web-Automation/actions/workflows/tests.yml)


## Project Overview 

This automation suite is designed to verify the core functionalities and security of the **OrangeHRM** login portal. The project ensures a reliable user experience by covering:

* **Authentication Flows:** Automating positive login scenarios with valid credentials. 
* **Negative Testing:** Validating error handling for invalid usernames or passwords to ensure system security. 
* **Feature Verification:** Testing supplementary functionalities like the "Forgot your password?" workflow. 
* **Edge Case Handling:** Ensuring all interactive elements on the login page respond correctly across different scenarios. 

## Tech Stack 💻

* **Language:** Python (The core programming language)
* **Automation Tool:** Selenium WebDriver  (For browser interaction and web element manipulation)
* **Test Framework:** Pytest (For test execution, assertions, and reporting)
* **Design Pattern:** Page Object Model (POM) (To ensure code reusability and maintainability)
* **CI/CD:** GitHub Actions (For automated testing on every code push)


## Technical Challenges 

### Handling Unstable Locators 
* **Challenge:** The "Forgot your password?" link and "Reset Password" button were initially flaky due to hidden whitespace and dynamic formatting in the HTML. Standard `text()` XPaths were failing with `TimeoutExceptions`.
* **Solution:** Implemented `normalize-space()` in XPath locators. This "cleaned" the text nodes by stripping leading/trailing whitespace and squashing multiple spaces, creating a much more resilient and stable test suite.