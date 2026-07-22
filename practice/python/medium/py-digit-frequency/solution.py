# Xom Data · Digit frequency
# Problem: https://xomdata.com/practice/py-digit-frequency
# Solved: 2026-07-22

def digit_frequency(number):
    result = {}
    for i in str(number):
        if int(i) >= 0:
            result[i] = result.get(i, 0) + 1
    return result
