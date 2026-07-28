# Xom Data · Consolidate inventory across warehouses
# Problem: https://xomdata.com/practice/py-inventory-merge
# Solved: 2026-07-28

def merge_inventory(warehouses):
    result = {}
    for warehouse in warehouses:
        for product, quantity in warehouse.items():
            result.setdefault(product, 0)
            result[product] += warehouse[product]
    return result

print(merge_inventory([{"a": 3, "b": 2}, {"a": 1, "c": 5}]))
