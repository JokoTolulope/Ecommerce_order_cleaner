# orders_data.py

orders = [
    {"id": 1, "customer": "  ahmed ALI ", "price": "25.5", "item": "keyboard"},
    {"id": 2, "customer": "SARA OKAFOR", "price": "100", "item": " Mouse"},
    {"id": 3, "customer": "john  bull", "price": "abc", "item": "monitor"},
    {"id": 4, "customer": "Tee", "price": None, "item": "laptop"},
    {"id": 5, "customer": "  chioma Eze", "price": "$45.00", "item": "HEADSET"},
    {"id": 6, "customer": "MUSA IBRAHIM  ", "price": "60.75", "item": "webcam"},
    {"id": 7, "customer": "grace", "price": "", "item": "cable"},
    {"id": 8, "customer": "  david O.  ", "price": "15", "item": "Charger "},
]

# print(orders)

#Create function to clean data

def clean_name(name):
    words = name.split()
    joined = " ".join(words)
    return joined.title()


#Test Function
#clean_name("     tolu     JOKO")

for order in orders:
    order["customer"] = clean_name(order["customer"])

# print(orders)

# Fix price
# float("abc")
# float("")
# float(None)
# TypeError: float() argument must be a string or a real number, not 'NoneType'
# ValueError: could not convert string to float: 'abc'


def clean_price(price):
    try:
        remove_symbl = price.replace("$","")
        cleaned = float(remove_symbl)
        return cleaned
    except (TypeError, ValueError, AttributeError):
        return None
    
# Test function
# print(clean_price("25.5"))
# print(clean_price("$45.00"))
# print(clean_price("abc"))
# print(clean_price(None))
# print(clean_price(""))

# Use function to clean orders price
for order in orders:
    order["price"] = clean_price(order["price"])

# print(orders)

# clean item
def clean_item(item):
    clean_space = item.strip()
    cleaned_item = clean_space.title()
    return cleaned_item

for order in orders:
    order["item"] = clean_item(order["item"])

print(orders)
        


# order summary
valid_orders = []
for order in orders:
    if order["price"] is not None:
        valid_orders.append(order)

print(valid_orders)

# same action as previous, just as list comprehension
# '''valid_order = [order for order in orders if order["price"] is not None]
# print(valid_order)'''

print(len(valid_orders))
print(len(orders))
bad_count = len(orders) - len(valid_orders)
print(bad_count)

# calculate total revenue for orders
prices = []
for order in valid_orders:
    prices.append(order["price"])
    
# prices = [order["price"] for order in valid_orders]

print(prices)
revenue = sum(prices)
print(revenue)

# Get the biggest order from the orders list
biggest_order = max(valid_orders, key = lambda order: order["price"] )
print(biggest_order)

#Final report
final_report = f"valid orders: {len(valid_orders)}, Bad orders: {bad_count}, Total revenue: ${revenue}, Biggest order: {biggest_order["customer"]} ({biggest_order["price"]})"
print(final_report)
