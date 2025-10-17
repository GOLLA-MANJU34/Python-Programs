r= int(input())
c= int(input())

for i in range(1,r+1):
    for s in range(i-1):
        print(" ", end="")
    for j in range(c):
        print("*", end="")
    print()