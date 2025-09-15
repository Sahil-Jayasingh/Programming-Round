products = [
    ("p001", 150.00, 5),
    ("p002", 200.00, 0),
    ("p003", 50.50, 10),
    ("p004", 999.99, 3),  #{Logical Error : 999.99 was in string)
    ("p005", 300.00, 0),
    ("p006", 75.00, -1) #{Good Practice ! : removal of extra comma }
]
def process_stock(product_list): #{Error: missing colon}
    total_value = 0
    out_of_stock_items = []

    for product in product_list:
        if(product[2]>0): #to keep a eye on the -1 qty in stock
            stock_value = product[1] * product[2]
            total_value += stock_value #{Logical Error : we weren't adding up the values)
        if product[2] <= 0:#{Logical Error : For out of stock items, we should check Quantity)
            out_of_stock_items.append(product[0]) #{Error: list uses append }
    return total_value, out_of_stock_items

stock_value, low_stock = process_stock(products)

print(f"Total value of all stock: {stock_value}")
print(f"Out of stock products: {low_stock}")
