# Python Program to Put Even and Odd elements of a List into two Different Lists

list = [10, 15, 20, 25, 30, 35]

even = []
odd = []

for i in list:
    if i % 2 == 0:
        even.append(i)
    else:
        odd.append(i)

print("Even List:", even)
print("Odd List:", odd) 