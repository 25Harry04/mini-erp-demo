from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from app.models import Employee, EmployeeUpdate, Stock, StockUpdate
from app.sheets import get_sheet
from app.logger import add_log

app = FastAPI(
    title="Mini ERP Demo",
    description="FastAPI + Google Sheets ERP demo",
    version="1.0.0"
)

app.mount("/static", StaticFiles(directory="static"), name="static")


@app.get("/")
def frontend():
    return FileResponse("static/index.html")


def get_next_id(sheet, id_column_name):
    records = sheet.get_all_records()

    if not records:
        return 1

    ids = [int(row[id_column_name]) for row in records if row.get(id_column_name)]
    return max(ids) + 1 if ids else 1


@app.post("/employee")
def create_employee(employee: Employee):
    sheet = get_sheet("Team")

    employee_id = get_next_id(sheet, "EmployeeID")
    score = 10 if employee.task_status.lower() == "completed" else 0

    sheet.append_row([
        employee_id,
        employee.name,
        employee.department,
        employee.task_status,
        score
    ])

    add_log(f"Employee {employee.name} added with score {score}", "EMPLOYEE")

    return {
        "message": "Employee task added successfully",
        "employee_id": employee_id,
        "employee": employee.name,
        "score": score
    }


@app.get("/employees")
def get_employees():
    sheet = get_sheet("Team")
    records = sheet.get_all_records()
    return {"total": len(records), "data": records}


@app.put("/employee/{employee_id}")
def update_employee(employee_id: int, employee: EmployeeUpdate):
    sheet = get_sheet("Team")
    records = sheet.get_all_records()

    for index, row in enumerate(records, start=2):
        if int(row["EmployeeID"]) == employee_id:
            score = 10 if employee.task_status.lower() == "completed" else 0

            sheet.update(f"A{index}:E{index}", [[
                employee_id,
                employee.name,
                employee.department,
                employee.task_status,
                score
            ]])

            add_log(f"Employee ID {employee_id} updated", "EMPLOYEE_UPDATE")

            return {
                "message": "Employee updated successfully",
                "employee_id": employee_id,
                "score": score
            }

    return {"message": "Employee not found"}


@app.delete("/employee/{employee_id}")
def delete_employee(employee_id: int):
    sheet = get_sheet("Team")
    records = sheet.get_all_records()

    for index, row in enumerate(records, start=2):
        if int(row["EmployeeID"]) == employee_id:
            sheet.delete_rows(index)
            add_log(f"Employee ID {employee_id} deleted", "EMPLOYEE_DELETE")
            return {"message": f"Employee ID {employee_id} deleted successfully"}

    return {"message": "Employee not found"}


@app.get("/performance")
def get_performance():
    sheet = get_sheet("Team")
    records = sheet.get_all_records()

    sorted_records = sorted(
        records,
        key=lambda x: int(x.get("Score", 0)),
        reverse=True
    )

    return {
        "message": "Team performance sorted by score",
        "data": sorted_records
    }


@app.post("/stock")
def create_stock(stock: Stock):
    sheet = get_sheet("Stock")

    item_id = get_next_id(sheet, "ItemID")
    closing_stock = stock.opening_stock + stock.received - stock.used

    sheet.append_row([
        item_id,
        stock.item_name,
        stock.opening_stock,
        stock.received,
        stock.used,
        closing_stock
    ])

    alert = None

    if closing_stock < 10:
        alert = f"Low stock alert: {stock.item_name} has only {closing_stock} left"
        add_log(alert, "STOCK_ALERT")
    else:
        add_log(f"Stock updated for {stock.item_name}", "STOCK")

    return {
        "message": "Stock added successfully",
        "item_id": item_id,
        "item": stock.item_name,
        "closing_stock": closing_stock,
        "alert": alert
    }


@app.get("/stock")
def get_stock():
    sheet = get_sheet("Stock")
    records = sheet.get_all_records()
    return {"total": len(records), "data": records}


@app.put("/stock/{item_id}")
def update_stock(item_id: int, stock: StockUpdate):
    sheet = get_sheet("Stock")
    records = sheet.get_all_records()

    for index, row in enumerate(records, start=2):
        if int(row["ItemID"]) == item_id:
            closing_stock = stock.opening_stock + stock.received - stock.used

            sheet.update(f"A{index}:F{index}", [[
                item_id,
                stock.item_name,
                stock.opening_stock,
                stock.received,
                stock.used,
                closing_stock
            ]])

            add_log(f"Stock item ID {item_id} updated", "STOCK_UPDATE")

            return {
                "message": "Stock updated successfully",
                "item_id": item_id,
                "closing_stock": closing_stock
            }

    return {"message": "Stock item not found"}


@app.delete("/stock/{item_id}")
def delete_stock(item_id: int):
    sheet = get_sheet("Stock")
    records = sheet.get_all_records()

    for index, row in enumerate(records, start=2):
        if int(row["ItemID"]) == item_id:
            sheet.delete_rows(index)
            add_log(f"Stock item ID {item_id} deleted", "STOCK_DELETE")
            return {"message": f"Stock item ID {item_id} deleted successfully"}

    return {"message": "Stock item not found"}


@app.get("/logs")
def get_logs():
    sheet = get_sheet("Logs")
    records = sheet.get_all_records()
    return {"total": len(records), "data": records}