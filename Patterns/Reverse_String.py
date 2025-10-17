
n = 1234

reverse_string = ""

while 0 < n:
    last = n % 10
    reverse_string += str(last)
    n = n // 10
    
print(reverse_string)