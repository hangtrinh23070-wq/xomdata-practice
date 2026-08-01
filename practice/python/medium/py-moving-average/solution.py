# Xom Data · Moving average over a window of k
# Problem: https://xomdata.com/practice/py-moving-average
# Solved: 2026-08-01

def moving_average(numbers, k):
    result = []
    if len(numbers) < k:
        return result
    for i in range(len(numbers) - k + 1):
        result.append(sum(numbers[i:i+k]) / k)
    return result
