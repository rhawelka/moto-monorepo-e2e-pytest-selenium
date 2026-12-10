import os

from dotenv import load_dotenv

load_dotenv()

BASE_URL = os.getenv("BASE_URL", "http://localhost:4200")
HEADLESS = os.getenv("HEADLESS", "false").strip().lower() in {"1", "true", "yes"}
WAIT_TIMEOUT = int(os.getenv("WAIT_TIMEOUT", "10"))
PAGE_LOAD_TIMEOUT = int(os.getenv("PAGE_LOAD_TIMEOUT", "30"))

TEST_USERNAME = os.getenv("TEST_USERNAME", "")
TEST_PASSWORD = os.getenv("TEST_PASSWORD", "")
TEST_EMAIL = os.getenv("TEST_EMAIL", "")
TEST_API_BASE_URL = os.getenv(
    "TEST_API_BASE_URL",
    "http://localhost:3000/api/v1",
).rstrip("/")
