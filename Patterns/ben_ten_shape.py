r = 5
c = 4

for i in range(r-1,-1,-1):
    for k in range(c-i):
        print(" ",end="")
    for j in range(2*i+1):
        print("*", end="")
    print()
    
for i in range(1,r):
    for k in range(r-1-i):
        print(" ",end="")
    for j in range(i*2+1):
        print("*", end="")
    print()