def typical_person(salaries):
    # salaries: one number per person in the room, in thousands
    # return the salary of a typical person
    # 使用 sorted() 生成新列表，避免修改原始输入
    s = sorted(salaries)
    n = len(s)
    mid = n // 2
    
    # 如果人数为奇数，直接返回正中间的数
    if n % 2 == 1:
        return s[mid]
    # 如果人数为偶数，返回中间两个数的平均值
    else:
        return (s[mid - 1] + s[mid]) / 2
    pass
