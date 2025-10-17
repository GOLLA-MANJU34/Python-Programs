# check the string is Anagram or not 
# Anagram means :
#     *same lenght of characters
#     *same characters in string 

str1 = "evil"
str2 = "vie"

sort_str1 = sorted(str1)
sort_str2 = sorted(str2)

if sort_str1 == sort_str2:
    print("Strings are Anagram")
else:
    print("Strings are not Anagram")