stock = {"collar": 3, "bowl": 5, "leash": 4, "brush": 2}
def read_amount(text):
    text = text.strip()
    if not text.isdigit():
        raise ValueError("amount must be a whole number")
    amount = int(text)
    if amount < 1 or amount > 5:
        raise ValueError("amount must be from 1 to 5")
    return amount
def sell(stock, product, amount):
    left = stock[product]
    if amount > left:
        raise ValueError(f"only {left} left")
    stock[product] = left - amount
def handle_line(stock, line):
    parts = line.split(":")
    if len(parts) != 2:
        raise ValueError("use the format 'product: amount'")
    product = parts[0].strip().lower()
    amount = read_amount(parts[1])
    sell(stock, product, amount)
    sale_record = (product, amount)
    return sale_record
sold = {}
accepted = 0
rejected = 0
while True:
    line = input("Enter a sale: ")
    if line.strip().lower() == "done":
        break
    try:
        sale_record = handle_line(stock, line)
        product, amount = sale_record
    except ValueError as error:
        rejected += 1
        print(f"{line} -> {error}")
    except KeyError as error:
        rejected += 1
        print(f"{line} -> unknown product {error}")
    else:
        sold[product] = sold.get(product, 0) + amount
        accepted += 1
        print(f"{line} -> sold")

print(f"Accepted sales: {accepted}")
print(f"Rejected sales: {rejected}")
if not sold:
    print("Sold: none")
else:
    print("Sold:")
    for product, amount in sold.items():
        print(f"  {product}: {amount}")

    best_product = ""
    best_amount = 0
    for product, amount in sold.items():
        if amount > best_amount:
            best_product = product
            best_amount = amount
    print(f"Best seller: {best_product} ({best_amount} pieces)")
out_of_stock = []
for product, amount in stock.items():
    if amount == 0:
        out_of_stock.append(product)
if out_of_stock:
    print(f"Out of stock: {', '.join(out_of_stock)}")
else:
    print("Out of stock: none")