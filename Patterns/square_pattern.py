r = int(input("Enter rows: "))
c = int(input("Enter columns: "))

for i in range(r):
    for j in range(c):
        print("*", end="")
        if j != c-1:
            print("_", end="")
    print()