# Xom Data · Median of a list
# Problem: https://xomdata.com/practice/py-median
# Solved: 2026-07-28

def median(numbers):
    numbers.sort()
    n = len(numbers)
    if len(numbers) % 2 == 0:
        return round((numbers[n//2 - 1] + numbers[n//2]) / 2, 2)
    else:
        return numbers[n//2]
