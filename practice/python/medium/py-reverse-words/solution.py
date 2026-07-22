# Xom Data · Reverse words in a string
# Problem: https://xomdata.com/practice/py-reverse-words
# Solved: 2026-07-21

def reverse_words(sentence):
    if sentence:
        list_sentence = sentence.split()
        list_sentence_reversed = list_sentence[::-1]
        return " ".join(list_sentence_reversed)
    else:
        return ""
