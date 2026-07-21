# Xom Data · Check palindrome
# Problem: https://xomdata.com/practice/py-palindrome
# Solved: 2026-07-21

def is_palindrome(text):
    return text.lower() == text.lower()[::-1] if text else True
