# Xom Data · Average score by class
# Problem: https://xomdata.com/practice/py-average-per-group
# Solved: 2026-07-21

def average_per_group(pairs):
    grades = {}
    time = {}
    result = {}

    # 1. Tính tổng điểm và số lần xuất hiện của từng lớp
    for group, grade in pairs:  # Đổi tên 'class' thành 'group' để tránh trùng từ khóa
        grades[group] = grades.get(group, 0) + grade
        time[group] = time.get(group, 0) + 1

    # 2. Tính điểm trung bình và làm tròn 2 chữ số thập phân
    for group in grades:
        avg = grades[group] / time[group]
        result[group] = round(avg, 2)

    # 3. Trả về kết quả dict
    return result
