# Xom Data · String compression
# Problem: https://xomdata.com/practice/py-run-length
# Solved: 2026-07-30

def run_length_encode(text):
    if not text:
        return ""
    current = text[0]
    count = 1
    result = []
    for char in text[1:]:
        if char == current:
            count += 1
        else:
            result.append(current)
            result.append(str(count))
            count = 1 
            current = char
    result.append(current)
    result.append(str(count))
    return "".join(result)
