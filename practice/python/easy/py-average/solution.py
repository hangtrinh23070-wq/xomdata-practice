# Xom Data · Average score by subject
# Problem: https://xomdata.com/practice/py-average
# Solved: 2026-07-21

def average_score(scores):
    if not scores:
        return 0
    else:
        average_score = sum(scores) / len(scores)
        return average_score
