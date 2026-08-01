# Xom Data · Distinct values per group
# Problem: https://xomdata.com/practice/py-distinct-per-group
# Solved: 2026-08-01

def distinct_per_group(pairs):
    values = {}
    result = {}
    for group, value in pairs:

        if group not in result:
            result[group] = result.get(group, 0) + 1
            values.setdefault(group,[])
            values[group].append(value)
        else:
            if value not in values[group]:
                result[group] += 1
    return result
