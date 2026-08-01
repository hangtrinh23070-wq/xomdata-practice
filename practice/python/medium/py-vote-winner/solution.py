# Xom Data · Voting winner
# Problem: https://xomdata.com/practice/py-vote-winner
# Solved: 2026-08-01

def vote_winner(votes):
    result = {}
    for i in votes:
        result[i] = result.get(i, 0) + 1
    result_sorted = sorted(result, key=result.get, reverse=True)
    winner = first_key = next(iter(result_sorted))
    return winner
