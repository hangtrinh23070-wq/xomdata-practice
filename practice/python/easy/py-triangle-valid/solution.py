# Xom Data · Check triangle sides
# Problem: https://xomdata.com/practice/py-triangle-valid
# Solved: 2026-07-21

def is_triangle(a, b, c):
    return a + b > c and a + c > b and b + c > a
