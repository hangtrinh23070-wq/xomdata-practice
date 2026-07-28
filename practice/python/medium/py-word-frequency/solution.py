# Xom Data · Word frequency count in text
# Problem: https://xomdata.com/practice/py-word-frequency
# Solved: 2026-07-28

def word_frequency(text):
    result = {}
    for word in text.split():
        result[word] = result.get(word, 0) + 1
    return result
