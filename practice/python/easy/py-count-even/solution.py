# Xom Data · Count products with an even code
# Problem: https://xomdata.com/practice/py-count-even
# Solved: 2026-07-21

def count_even(numbers):
    count_even = 0
    for i in numbers:
        if i % 2 == 0:
            count_even += 1
    return count_even
