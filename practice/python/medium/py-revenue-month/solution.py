# Xom Data · Total revenue by month
# Problem: https://xomdata.com/practice/py-revenue-month
# Solved: 2026-07-21

def revenue_by_month(records):
    result = {}
    for month, amount in records:
        result[month] = result.get(month, 0) + amount
    return result
