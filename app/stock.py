from app.sheets import get_sheet

def add_stock(stock):
    sheet = get_sheet("Stock")

    closing=stock.opening_stock + stock.received - stock.used
    sheet.append_row([stock.item_id, stock.item_name, stock.opening_stock, stock.received, stock.used, closing])    
    return closing