import os
import json
import gspread
from google.oauth2.service_account import Credentials
from app.config import SHEET_NAME

SCOPES = [
    "https://www.googleapis.com/auth/spreadsheets",
    "https://www.googleapis.com/auth/drive"
]


def get_credentials():
    google_credentials = os.getenv("GOOGLE_CREDENTIALS_JSON")

    if google_credentials:
        credentials_dict = json.loads(google_credentials)
        return Credentials.from_service_account_info(
            credentials_dict,
            scopes=SCOPES
        )

    return Credentials.from_service_account_file(
        "credentials.json",
        scopes=SCOPES
    )


def get_sheet(sheet_name):
    creds = get_credentials()
    client = gspread.authorize(creds)
    spreadsheet = client.open(SHEET_NAME)
    return spreadsheet.worksheet(sheet_name)