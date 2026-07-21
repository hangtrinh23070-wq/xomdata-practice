# Xom Data · Count digits in the password
# Problem: https://xomdata.com/practice/py-count-digits
# Solved: 2026-07-21

def count_digits(text):
    number_count = 0
    for i in text:
        if i in ["0","1","2","3","4","5","6","7","8","9"]:
            number_count += 1
    return number_count
