# 🧪 Playwright Python Automation – OrangeHRM

This repository contains an **end-to-end UI automation framework** built using **Python + Playwright** for testing the **OrangeHRM demo application**.

---

## 🔧 Tech Stack

* **Language:** Python 3
* **Automation Tool:** Playwright
* **Test Framework:** Pytest
* **Design Pattern:** Page Object Model (POM)
* **Reporting:** Playwright HTML Report
* **Version Control:** Git & GitHub

---

## 📂 Project Structure

```
playwright-python-orangehrm/
│
├── pages/                # Page Object classes
│   ├── login_page.py
│   └── dashboard_page.py
│
├── tests/                # Test cases
│   ├── test_login.py
│   └── test_employee.py
│
├── utils/                # Utilities & helpers
│   └── config.py
│
├── pytest.ini             # Pytest configuration
├── requirements.txt       # Project dependencies
├── .gitignore             # Ignored files & folders
└── README.md              # Project documentation
```

---

## 🌐 Application Under Test

* **OrangeHRM Demo URL:**
  [https://opensource-demo.orangehrmlive.com/](https://opensource-demo.orangehrmlive.com/)

---

## ✅ Test Scenarios Covered

### 🔐 Login

* Valid login
* Invalid login
* Empty credentials validation

### 👤 Employee Management

* Add new employee
* Edit employee details
* Search employee

---

## ⚙️ Setup Instructions

### 1️⃣ Clone the repository

```bash
git clone https://github.com/RDVishnoi/playwright-python-orangehrm-.git
cd playwright-python-orangehrm
```

---

### 2️⃣ Create virtual environment

```bash
python3 -m venv venv
source venv/bin/activate   # Linux / Mac
```

---

### 3️⃣ Install dependencies

```bash
pip install -r requirements.txt
```

---

### 4️⃣ Install Playwright browsers

```bash
playwright install
```

---

## ▶️ Run Tests

### Run all tests

```bash
pytest
```

### Run with HTML report

```bash
pytest --html=report.html
```

---

## 📊 Test Report

After execution, Playwright generates:

* Console logs
* HTML report (if enabled)
* Screenshots on failure (if configured)

---

## 🧠 Key Highlights

✔ Page Object Model (POM)
✔ Clean folder structure
✔ Git best practices followed
✔ No environment files committed
✔ Scalable for real projects

---

## 🚀 Future Enhancements

* GitHub Actions CI/CD
* Parallel test execution
* Cross-browser testing
* Allure reporting
* API + UI hybrid framework

---

## 👨‍💻 Author

**Ram Vishnoi**
Automation Test Engineer (Python | Playwright)

📌 GitHub: [https://github.com/RDVishnoi](https://github.com/RDVishnoi)
