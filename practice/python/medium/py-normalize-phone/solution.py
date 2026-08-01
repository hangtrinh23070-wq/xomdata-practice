# Xom Data · Normalize phone numbers
# Problem: https://xomdata.com/practice/py-normalize-phone
# Solved: 2026-08-01

def normalize(phone):
   return "".join(char for char in phone if char.isdigit())
