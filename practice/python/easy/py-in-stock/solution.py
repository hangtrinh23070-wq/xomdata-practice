# Xom Data · Count in-stock products
# Problem: https://xomdata.com/practice/py-in-stock
# Solved: 2026-07-21

def count_in_stock(quantities):
    return sum(quantity > 0 for quantity in quantities)
