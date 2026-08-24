def sum_of_squares(lst):
    total = 0
    for x in lst:
        total += x ** 2
    return total

print(sum_of_squares([1, 2, 5, 6]))