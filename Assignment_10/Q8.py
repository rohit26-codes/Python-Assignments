# Write a program to create a duplicate of an existing list. It should not point to
# same list.
a = [20, 40, 60, 80]
b = []
for i in a:
    b.append(i)
print("Original list=", a)
print("Dublicate list=", b)