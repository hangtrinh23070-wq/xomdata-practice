# Xom Data · Rotate list to the right
# Problem: https://xomdata.com/practice/py-rotate-list
# Solved: 2026-07-30

def rotate(items, k):
    if len (items) == 0:
        return []
    if len(items) == k:
        return items
    else:
        if len(items) < k:
            k = k - len(items)
        return items[len(items) - k:] + items[:len(items) - k]
