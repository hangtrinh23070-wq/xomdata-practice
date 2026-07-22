# Xom Data · Valid parentheses
# Problem: https://xomdata.com/practice/py-balanced-brackets
# Solved: 2026-07-22

def is_balanced(text):
    count = 0
    for i in text:
        if i == "(":
            count += 1
        elif i == ")":
            count -= 1
            if count < 0:
                return False
    return count == 0
