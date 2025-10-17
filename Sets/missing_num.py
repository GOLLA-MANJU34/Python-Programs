s = {1,2,3,5}

# li = list(s)
# li.sort()
# last = li[len(li)-1]
# for i in range(1,last+1):
#     if i not in li:
#          print(i)


n = len(s)
total_sum = (n+1) * (n+2) // 2
sum = sum(s)

print(total_sum-sum)