

📋 Project Overview

This project automates the Login Page functionality of TryTestingThis using Selenium WebDriver with Python. 

The framework is developed using the Page Object Model (POM) design pattern to improve code readability, maintainability, and reusability.

PyTest is used for test execution, and PyTest-HTML is used to generate detailed HTML reports.

The automation script verifies successful login functionality using valid credentials and captures screenshots after successful execution.

---

🧰 Tools and Technologies Used

- Programming Language: Python
  
- Automation Tool: Selenium WebDriver
  
- Testing Framework: PyTest
  
- Design Pattern: Page Object Model (POM)
  
- Reporting Tool: PyTest-HTML
  
- Browser: Google Chrome

---

 📂 Project Structure

```bash
trytestingthis-login-automation-pom/

│
├── base_pages/
│   └── login_page.py
│
├── test_cases/
│   └── login_test.py
│
├── reports/
│   └── report1.html
│
├── screenshots/
│   └── successful_login.png

```

---

⚙️ Installation

1️⃣ Clone the Repository

```bash
git clone <repository-url>
```

2️⃣ Navigate to Project Folder

```bash
cd trytestingthis-login-automation-pom
```

3️⃣ Install Required Dependencies

```bash
pip install -r requirements.txt
```

---

▶️ Run the Test

```bash
pytest -v --html=reports/report1.html
```

---

✅ Test Scenario – Verify Successful Login

| Step | Action | Expected Result |

|------|---------|----------------|

| 1 | Launch the site https://trytestingthis.netlify.app/ | Login page should open |

| 2 | Enter username `test` | Username entered successfully |

| 3 | Enter password `test` | Password entered successfully |

| 4 | Click the Login button | User redirected to success page |

| 5 | Verify message `"Successful"` | Login confirmed |

| 6 | Capture screenshot | Screenshot saved in screenshots folder |

---

📊 Test Execution Summary

| Result | Count |

|--------|-------|

| ✅ Passed | 1 |

| ❌ Failed | 0 |

| ⏩ Skipped | 0 |

---

🧠 Key Highlights

- Implemented Page Object Model (POM) architecture
  
- Automated login functionality using Selenium WebDriver
  
- Executed test cases using PyTest framework
  
- Generated detailed HTML execution reports
  
- Captured screenshots after successful login
  
- Improved code reusability and maintainability

---

📸 Screenshot

Successful Login Screenshot stored in:

```bash
screenshots/successful_login.png
```

---

👩‍💻 Author

Usha Nazare

Aspiring Automation Test Engineer | Selenium Python Enthusiast

---

📌 Project Type

Practice Automation Testing Project
