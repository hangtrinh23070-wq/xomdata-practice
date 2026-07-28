# Xom Data · Convert a number to binary
# Problem: https://xomdata.com/practice/py-int-to-binary
# Solved: 2026-07-28

def to_binary(number):
    binary = []
    original_number = number
    while number > 0:
        x = number % 2
        number = number // 2
        binary.append(x)
    result = "".join([str(i) for i in binary[::-1]])
    return result if original_number > 0 else 0

print(to_binary(0))
