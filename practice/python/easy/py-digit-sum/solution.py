# Xom Data · Sum of digits in the code
# Problem: https://xomdata.com/practice/py-digit-sum
# Solved: 2026-07-21

def digit_sum(number):
    return sum(int(char) for char in str(number))
