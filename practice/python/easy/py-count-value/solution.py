# Xom Data · Count occurrences of a code
# Problem: https://xomdata.com/practice/py-count-value
# Solved: 2026-07-21

def count_value(items, target):
    return sum(1 for item in items if item == target)
