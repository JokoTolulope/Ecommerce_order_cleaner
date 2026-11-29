prices = [10,20,30]
# for loop
new_price = []
for price in prices:
    new_price.append(price + 5)
    
print(new_price)
# List compehension
new_price = [price + 5 for price in prices]
print(new_price)

#map with custom function
def add_price(price):
    return price + 5
    
new_price = list(map(add_price, prices))
print(new_price)
# map with lambda function
new_price = list(map(lambda n: n + 5, prices))
print(new_price)

for price in prices:
    prices[price] = prices[price] + 5

print(prices)