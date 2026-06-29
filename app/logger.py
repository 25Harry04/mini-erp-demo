from app.sheets import get_sheet
from datetime import datetime

def add_log(message,log_type):
    sheet=get_sheet("Logs")
    sheet.append_row([datetime.now().strftime("%Y-%m-%d %H:%M:%S"),log_type,message])