# Python Program to Find the Intersection of Two Lists

list1 = [1, 2, 3, 4, 5]
list2 = [4, 5, 6, 7, 8]

result = []

for i in list1:
    if i in list2:
        if i not in result:
            result.append(i)
print(result)