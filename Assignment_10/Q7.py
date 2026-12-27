# Write a program to create a new list from existing list which contains cube of
# each number of list.
li = [2, 3, 4, 5]
li2 = []
for i in li:
    li2.append(i * i * i)
print("Cube list =", li2)