def find_min(lst):
    min_val = lst[0]
    for x in lst[1:]:
        if x < min_val:
            min_val = x
    return min_val

data = [23, 5, 67, 12, 8]
print(find_min(data))  