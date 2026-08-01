# Xom Data · Roman to integer
# Problem: https://xomdata.com/practice/py-roman-to-int
# Solved: 2026-08-01

def roman_to_int(s):
    trans = {
        'I': 1,
        'V': 5,
        'X': 10,
        'L': 50,
        'C': 100,
        'D': 500,
        'M': 1000
    }
    
    result = 0
    n = len(s)
    
    for i in range(n):
        # Nếu ký tự hiện tại nhỏ hơn ký tự tiếp theo -> TRỪ
        if i < n - 1 and trans[s[i]] < trans[s[i+1]]:
            result -= trans[s[i]]
        # Ngược lại (hoặc là ký tự cuối cùng) -> CỘNG
        else:
            result += trans[s[i]]
            
    return result
