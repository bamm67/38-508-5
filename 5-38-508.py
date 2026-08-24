def find_index(ls, k):
    for i in range(len(ls)):
        if ls[i] == k:
            return i
    return -1  

print(find_index([10, 20, 30, 40], 30))  
print(find_index([10, 20, 30, 40], 99))  