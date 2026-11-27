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

print(orders)



