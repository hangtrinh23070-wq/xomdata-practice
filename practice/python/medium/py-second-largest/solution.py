# Xom Data · Second largest value
# Problem: https://xomdata.com/practice/py-second-largest
# Solved: 2026-08-01

def second_largest(numbers):
    numbers = set(numbers)
    if not numbers or len(numbers) == 1:
        return None
    else:
        numbers = list(numbers)
        numbers.sort()
        return numbers[-2]
