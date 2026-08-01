# Xom Data · Count pairs with a target sum
# Problem: https://xomdata.com/practice/py-two-sum-count
# Solved: 2026-08-01

def count_pairs(numbers, target):
    result = 0
    for i in range(len(numbers)):
        for j in range (len(numbers)):
            if numbers[i] + numbers[j] == target and i != j:
                print(numbers[i])
                print(numbers[j])
                result += 1
    return int(result / 2)
