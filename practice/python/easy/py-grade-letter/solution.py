# Xom Data · Letter grade from score
# Problem: https://xomdata.com/practice/py-grade-letter
# Solved: 2026-07-21

def grade_letter(score):
    return "A" if score >= 90 else ("B" if 80 <= score < 90 else ("C" if 70 <= score < 80 else("D" if 60 <= score < 70 else "F")))
