# Xom Data · Extract domain from email
# Problem: https://xomdata.com/practice/py-email-domain
# Solved: 2026-08-01

def get_domain(email):
    return email.split('@')[-1]
