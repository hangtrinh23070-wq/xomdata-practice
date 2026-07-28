# Xom Data · Group products by category
# Problem: https://xomdata.com/practice/py-group-category
# Solved: 2026-07-28

def group_by_category(items):
    result={}
    for product, category in items:
        result.setdefault(category, [])
        result[category].append(product)
    return result
