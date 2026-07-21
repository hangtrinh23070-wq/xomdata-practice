# Xom Data · Generate initials
# Problem: https://xomdata.com/practice/py-initials
# Solved: 2026-07-21

def get_initials(full_name):
    return "".join(i.upper()[0] for i in (full_name).split(" ")) if full_name else ""
