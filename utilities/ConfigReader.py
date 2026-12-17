
from pathlib import Path
from dotenv import load_dotenv
import os

# Locate the project folder
PROJECT_ROOT = Path(__file__).resolve().parent.parent

# Load the .env file
ENV_FILE = PROJECT_ROOT / ".env"
load_dotenv(ENV_FILE)


class ConfigReader:

    @staticmethod
    def get_url():
        return os.getenv("URL")

    @staticmethod
    def get_browser():
        return os.getenv("BROWSER", "chrome").lower()

    @staticmethod
    def get_login_title():
        return os.getenv("LOGIN_TITLE")

    @staticmethod
    def get_home_title():
        return os.getenv("HOME_TITLE")
