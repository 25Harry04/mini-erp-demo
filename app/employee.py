from app.sheets import get_sheet

def add_employee(employee):
    sheet =get_sheet("Team")

    score=10 if employee.task_status.lower() == "completed" else 0

    sheet.append_row([employee.employee_id, employee.name, employee.department, employee.task_status, score])
    return score