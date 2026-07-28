# Xom Data · Longest continuous increasing subsequence
# Problem: https://xomdata.com/practice/py-longest-run
# Solved: 2026-07-28

def longest_increasing_run(numbers):
    if not numbers: 
        return 0
    result = 1
    for i in range(len(numbers) - 1):
        if numbers[i] < numbers[i+1]:
            result += 1
        else:
            break
    return result
