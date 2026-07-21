# Xom Data · Most frequent character
# Problem: https://xomdata.com/practice/py-most-frequent
# Solved: 2026-07-21

def most_frequent(text):
    count = {}

    for char in text:
        if char in count:
            count[char] +=1
        else:
            count[char] = 1
    max_count = max(count.values())

    for char in text:
        if count[char] == max_count:
            return char
