# Python Program to Sort the List According to the Second Element in Sublist

list1 = [[1, 5], [2, 3], [4, 1], [3, 2]]

list1.sort(key=lambda x: x[1])

print("Sorted List:", list1)