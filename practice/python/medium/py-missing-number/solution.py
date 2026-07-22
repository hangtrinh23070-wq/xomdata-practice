# Xom Data · Missing number
# Problem: https://xomdata.com/practice/py-missing-number
# Solved: 2026-07-22

def missing_number(numbers):
    ex_num = (len(numbers) + 1)
    ex_sum = (1 + ex_num) * ex_num / 2
    return int(ex_sum - sum(numbers))
