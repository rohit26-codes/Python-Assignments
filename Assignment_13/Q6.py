# Python Program to Multiply All the Items in a Dictionary
dict = {1:2, 2:3, 3:4, 4:5}
Multiply = 1
for i in dict:
    Multiply = Multiply * dict[i]
print("Multiplication of dictionary values:", Multiply)