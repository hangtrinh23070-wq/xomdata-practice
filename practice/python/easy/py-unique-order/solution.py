# Xom Data · Remove duplicate names from the invite list
# Problem: https://xomdata.com/practice/py-unique-order
# Solved: 2026-07-21

def unique(items):
    uni_list = []
    for item in items:
        if item not in uni_list: 
            uni_list.append(item)
    return uni_list
