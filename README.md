# Ecommerce Order Cleaner
A python project that cleans messy ecommerce order data and prints a summary report.

## The problem
Order data often arrives messy. In this project, each order is a dictionary wrapped in a list, with problems like:
* Customer names with extra spaces and inconsistent capital letters ("  ahmed ALI ")

* Prices stored as text ("25.5"), with currency symbols ("$45.00"), or invalid ("abc", None, "")

* Item names with stray spaces and mixed capitals (" Mouse", "HEADSET")

## What this repo does
1. Cleans names and Items by trimming spaces and fixing capitalization

2. Converts prices to numbers, removing $ signs and using try/except to catch bad values

3. Filters out invalid orders (those without a usable price)

4. Prints a summary report: valid orders, bad orders, total revenue, and the biggest order

## Before and after
Before:
{"id": 1, "customer": "  ahmed ALI ", "price": "25.5", "item": "keyboard"}

After:
{'id': 1, 'customer': 'Ahmed Ali', 'price': 25.5, 'item': 'Keyboard'}

## Project structure
Ecommerce_Order_Cleaner
├── orders_data.py
└── README.md

## How to run
1. Make sure Python 3 is installed.
2. Clone the repo:
git clone https://github.com/JokoTolulope/Ecommerce_order_cleaner.git
3. Move into the folder and run:
python order_cleaner.py

## Output
valid orders: 5

Bad orders: 3

Total revenue: $246.25

Biggest order: Sara Okafor ($100.00)

## Python concepts practiced
* Functions and methods, with return
* Dictionaries and lists
* String methods (strip, split, join, title, replace)
* Type casting (float)
* try / except for handling bad data
* List comprehensions and sum
* max with a key and a lambda
* f-strings and number formatting
* Classes (OrderCleaner)
* Git and Github workflow

## Possible next steps
* Read orders from a CSV file instead of a hardcoded list
* Save the cleaned orders to a new file
* Report which orders were rejected and why