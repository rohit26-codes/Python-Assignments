# Write a program to remove all occurrences of a given element in the list.
a = [10, 20, 30, 20, 40, 20]

n = int(input("Enter number to remove: "))
b=[]
for i in a:
    if i != n:
        b.append(i)
print("Updated list =", b)