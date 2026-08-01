# Xom Data · Top-selling employee per region
# Problem: https://xomdata.com/practice/py-top-seller-region
# Solved: 2026-08-01

def top_seller(records):
    sales = {}
    for region, emp, revenue in records:
        sales.setdefault(region, {})
        sales[region].setdefault(emp, 0)
        sales[region][emp] += revenue
    result = {}
    for region, emp_detail in sales.items():
        best_emp = max(emp_detail, key=emp_detail.get)
        result[region] = best_emp

    return result
