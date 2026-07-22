# Xom Data · Count word occurrences
# Problem: https://xomdata.com/practice/py-count-occurrences-word
# Solved: 2026-07-22

def count_word(text, target):
    return sum(1 for i in text.lower().split() if i == target.lower())
