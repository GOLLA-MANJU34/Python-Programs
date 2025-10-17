def first_largest_num(li):
    largest = second_largest = float('-inf')
    for i in range(1,len(li)):
        if (largest < li[i]):
            second_largest = largest
            largest = li[i]
    return max,second_largest


li = [3, 5, 6, 8, 2, 10]


largest, second_largest = first_largest_num(li)

if second_largest == float('-inf'):
    print("no second largest")
else:
    print(second_largest)