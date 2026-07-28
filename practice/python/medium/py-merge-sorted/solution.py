# Xom Data · Merge two sorted lists
# Problem: https://xomdata.com/practice/py-merge-sorted
# Solved: 2026-07-28

def merge_sorted(a, b):
    for i in b:
        a.append(i)
    return sorted(a)
