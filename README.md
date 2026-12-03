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

Start the application, adjust `BASE_URL` in `.env` if needed, then run the
smoke test:

```powershell
pytest
```

`.env` is loaded automatically and is ignored by Git. The browser is visible by
default; set `HEADLESS=true` in `.env` to run it headlessly.
