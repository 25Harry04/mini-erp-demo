from dotenv import load_dotenv
import os

load_dotenv()

APP_NAME = os.getenv("APP_NAME")
SHEET_NAME = os.getenv("SHEET_NAME")