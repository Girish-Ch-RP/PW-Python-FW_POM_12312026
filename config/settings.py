from pathlib import Path
from dotenv import load_dotenv
import os



# Project Root Directory
ROOT_DIR = Path(__file__).resolve().parent.parent

# Load environment variables
load_dotenv(ROOT_DIR / ".env")

# Application configuration
ENVIRONMENT = os.getenv("ENVIRONMENT","QA")
BASE_URL = os.getenv("BASE_URL","")
API_BASE_URL = os.getenv("API_BASE_URL","")

# Browser configuration
BROWSER = os.getenv("BROWSER", "chromium")

HEADLESS = os.getenv("HEADLESS", "true").lower() == "true"


# Database configuration
DB_SERVER = os.getenv("DB_SERVER", "")

DB_PORT = os.getenv("DB_PORT", "1433")

DB_NAME = os.getenv("DB_NAME", "")

DB_USER = os.getenv("DB_USER", "")

DB_PASSWORD = os.getenv("DB_PASSWORD", "")

DB_DRIVER = os.getenv(
    "DB_DRIVER",
    "ODBC Driver 18 for SQL Server"
)

DB_TRUST_SERVER_CERTIFICATE = os.getenv(
    "DB_TRUST_SERVER_CERTIFICATE",
    "no"
)


