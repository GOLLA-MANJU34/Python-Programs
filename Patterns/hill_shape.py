r = 5
c = 4

for i in range(1,r+1):
    for k in range(c-i+1):
        print(" ",end="")
    for j in range(1, (2*i)):
        print("*", end="")
    print()
    
for i in range(r-1,-1,-1):
    for k in range(c-i+1):
        print(" ",end="")
    for j in range(1, (2*i)):
        print("*", end="")
    print()
    