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


class OrderCleaner:
    def __init__(self, orders):
        self.orders = orders
    
    def clean_name(self, name):
        words = name.split()
        joined = " ".join(words)
        return joined.title()
    
    def clean_price(self, price):
        try:
            remove_symbl = price.replace("$","")
            cleaned = float(remove_symbl)
            return cleaned
        except (TypeError, ValueError, AttributeError):
            return None
    
    def clean_item(self, item):
        clean_space = item.strip()
        cleaned_item = clean_space.title()
        return cleaned_item
    
    def clean_all(self):
        for order in self.orders:
            order["customer"] = self.clean_name(order["customer"])
            order["price"] = self.clean_price(order["price"])
            order["item"] = self.clean_item(order["item"])
        return orders
    
    def get_valid_orders(self):
        valid_orders = []
        for order in self.orders:
            if order["price"] is not None:
                valid_orders.append(order)
        return valid_orders
        
    def total_revenue(self):
         valid_orders = self.get_valid_orders()
         return sum([order["price"] for order in valid_orders])  
        
    
    def biggest_order(self):
        valid_orders = self.get_valid_orders()
        return max(valid_orders, key = lambda order: order["price"] )
    
    def summary(self):
        valid = self.get_valid_orders()
        biggest = self.biggest_order()
        revenue = self.total_revenue()
        bad_order = len(self.orders) - len(valid)
        print(f"valid orders: {len(valid)}")
        print(f"Bad orders: {bad_order}")
        print(f"Total revenue: ${revenue:.2f}")
        print(f"Biggest order: {biggest["customer"]} (${biggest["price"]:.2f})")
        

if __name__ == "__main__":
    from orders_data import orders
    
    cleaner = OrderCleaner(orders)
    print(cleaner.clean_all())
    cleaner.summary()
