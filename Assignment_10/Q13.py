# Write a program to print list after removing even numbers.
a = [10, 15, 20, 25, 30, 35, 40]
b = []
for i in a:
    if i % 2 != 0:
        b.append(i)
print("List after removing even numbers =", b)