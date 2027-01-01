# Python Program to Count the Frequency of Words Appearing in a String Using
# a Dictionary
string = "apple banana apple mango banana apple"
worlds = string.split()
dict = {}
for i in worlds:
    if i in dict:
        dict[i] += 1
    else:
        dict[i] = 1
print(dict)