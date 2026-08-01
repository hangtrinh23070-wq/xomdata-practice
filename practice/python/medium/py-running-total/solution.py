# Xom Data · Cumulative total by day
# Problem: https://xomdata.com/practice/py-running-total
# Solved: 2026-08-01

def running_total(numbers):
    result = []
    total = 0
    for i in numbers:
        total += i
        result.append(total)
    return result
