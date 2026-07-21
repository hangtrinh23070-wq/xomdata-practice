# Xom Data · Mask phone number
# Problem: https://xomdata.com/practice/py-mask-phone
# Solved: 2026-07-21

def mask_phone(phone):
    if len(phone) <= 3:
        return phone
    else:
        phone = f'{(len(phone) - 3) * "*"}{phone[-3::1]}'
        return phone
