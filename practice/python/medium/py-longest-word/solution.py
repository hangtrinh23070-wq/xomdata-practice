# Xom Data · Longest word in a sentence
# Problem: https://xomdata.com/practice/py-longest-word
# Solved: 2026-07-28

def longest_word(sentence):
    len_word = []
    for word in sentence.split():
        len_word.append(len(word))
    max_len = max(len_word)
    longest_word = [i for i in sentence.split() if len(i) == max_len]
    return longest_word[0]
