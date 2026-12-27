# Write a program to find the second largest element in the list.
li = [10, 50, 30, 20, 40]

largest = li[0]
second = li[0]
for i in li:
    if i > largest:
        second = largest
        largest = i

    elif i > second and i != largest:
        second = i 
print("Second largest =", second)

