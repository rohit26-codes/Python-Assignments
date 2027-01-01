# Python Program to Sum All the Items in a Dictionary

dict = {1:10, 2:20, 3:30, 4:40}
sum = 0
for i in dict:
    sum = sum + dict[i]
print("Sum of dictionary values:", sum)