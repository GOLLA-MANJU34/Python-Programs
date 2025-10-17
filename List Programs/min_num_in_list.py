def first_largest_num(li):
    li.sort()
    max = li[0]
    for i in range(1,len(li)-1):
        if (max < li[i]):
            max = li[i]
       
    return max


li = [3, 5, 6, 8, 2, 10]


print(first_largest_num(li))