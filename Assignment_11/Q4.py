# Python Program to Find the Second Largest Number in a List Using Bubble sort

list1 = [10, 50, 20, 40, 30]
n = len(list1)

for i in range(n):
    for j in range(0, n-i-1):
        if list1[j] > list1[j+1]:
             list1[j], list1[j+1] = list1[j+1], list1[j]

print("Sorted List:", list1)
print("Second Largest Number:", list1[-2])