# Xom Data · Alternate-merge two lists
# Problem: https://xomdata.com/practice/py-merge-alternate
# Solved: 2026-07-21

def merge_alternate(list1, list2):
    merge_list = []
    if len(list1) >= len(list2):
        for i in range(len(list2)):
            merge_list.append(list1[i])
            merge_list.append(list2[i])
        merge_list = merge_list + (list1[(len(list2)):])
        return merge_list
    else:
        for i in range(len(list1)):
            merge_list.append(list1[i])
            merge_list.append(list2[i])
        merge_list = merge_list + (list2[len(list1):])
        return merge_list
