# Playwright Python Automation Framework

## Overview

A Python-based test automation framework built using **Playwright, Pytest, and Python**.

The framework supports:

- UI Automation using Playwright
- API Automation using Python Requests
- Database Validation using PyODBC and SQL Server
- Page Object Model (POM)
- Reusable API client
- Centralized configuration management
- Environment variable management using `.env`
- Logging and execution monitoring
- Screenshots, videos, and Playwright traces
- Allure reporting
- Parallel test execution using pytest-xdist
- CI/CD integration using GitHub Actions

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Programming language |
| Playwright | UI automation |
| Pytest | Test execution framework |
| Requests | API automation |
| PyODBC | Database connectivity |
| SQL Server | Database |
| Allure | Test reporting |
| pytest-xdist | Parallel execution |
| python-dotenv | Configuration management |
| GitHub Actions | CI/CD |

## Project Architecture

```text
PW-Python-FW/
│
├── api/
│   ├── base_client.py
│   └── user_api.py
│
├── config/
│   └── settings.py
│
├── database/
│   └── db_helper.py
│
├── pages/
│   ├── base_page.py
│   ├── login_page.py
│   └── dashboard_page.py
│
├── tests/
│   ├── ui/
│   ├── api/
│   ├── db/
│   └── integration/
│
├── utils/
│   └── logger.py
│
├── reports/
├── logs/
├── test-results/
│
├── conftest.py
├── pytest.ini
├── requirements.txt
├── .env
├── .env.example
├── .gitignore
└── README.md
```

## Prerequisites

Install the following:

- Python 3.10 or higher
- VS Code or another Python IDE
- Git
- Microsoft ODBC Driver 18 for SQL Server (for database tests)
- Allure CLI (for viewing Allure reports)

## Installation and Setup

### 1. Clone the repository

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
cd PW-Python-FW_12282026
```

### 2. Create a virtual environment

```bash
python3 -m venv .venv
```

### 3. Activate the virtual environment

macOS / Linux:

```bash
source .venv/bin/activate
```

Windows:

```bash
.venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Install Playwright browsers

```bash
playwright install
```

### 6. Configure environment variables

Create a `.env` file in the project root.

Use `.env.example` as the template.

Configure application URLs, browser settings, and database credentials.

**Never commit your actual `.env` file or database passwords to GitHub.**

## Test Execution

### Run all tests

```bash
pytest tests/ -v
```

### Run UI tests

```bash
pytest tests/ui/ -v
```

### Run API tests

```bash
pytest tests/api/ -v
```

### Run database tests

```bash
pytest tests/db/ -v
```

### Run smoke tests

```bash
pytest -m smoke -v
```

### Run regression tests

```bash
pytest -m regression -v
```

## Parallel Execution

Execute tests using two workers:

```bash
pytest tests/ -n 2 -v
```

## Logging

Framework execution logs are stored in:

```text
logs/automation.log
```

The logger captures execution information, warnings, and errors wherever logging statements are configured.

## Screenshots, Videos and Traces

Run UI tests with failure artifacts enabled:

```bash
pytest tests/ui/ -v \
--tracing retain-on-failure \
--screenshot only-on-failure \
--video retain-on-failure \
--output=test-results
```

Execution artifacts are stored under:

```text
test-results/
```

## Allure Reporting

Generate Allure results:

```bash
pytest tests/ --alluredir=allure-results
```

Open the report:

```bash
allure serve allure-results
```

## CI/CD

GitHub Actions is the planned CI/CD platform for this framework.

The workflow will automate test execution and publish test results when configured.

## Framework Features

- Reusable Page Object Model
- Centralized browser and environment configuration
- Reusable API methods (GET, POST, PUT, PATCH, DELETE)
- Database connectivity and SQL validation
- Pytest fixtures for resource management
- Parameterized database queries
- Centralized logging
- Failure screenshots, videos, and traces
- Allure reporting
- Parallel execution

## Author

**Python Playwright Automation Framework**

