# moto-monorepo-e2e-pytest-selenium
End-to-end tests for moto-monorepo using pytest and Selenium.

## Requirements

- Python 3.10 or later
- Google Chrome

Selenium Manager will locate or download the matching ChromeDriver when the
tests run.

## Setup (Windows PowerShell)

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
Copy-Item .env.example .env
```

If PowerShell prevents virtual environment activation, run this once in the
current terminal and activate again:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
```

## Run

Start the application and its local test API, then set `BASE_URL`,
`TEST_EMAIL`, `TEST_USERNAME`, and `TEST_PASSWORD` in `.env` for an active
administrator test account. The inactive-account test uses the same
administrator credentials to create a uniquely named `SUSPENDED` test user
through `TEST_API_BASE_URL`; that API URL is restricted to localhost. The
inactive test user remains in the local test database after the run because
the provided API contract does not include a delete endpoint.

Run the suite with:

```powershell
pytest
```

`.env` is loaded automatically and is ignored by Git. The browser is visible by
default; set `HEADLESS=true` in `.env` to run it headlessly.
