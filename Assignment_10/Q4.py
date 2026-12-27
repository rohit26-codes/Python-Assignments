# Write a program to reverse the list.
li = [10, 20, 30, 40, 50]
b = []
for i in range(len(li)-1, -1, -1):
    b.append(li[i])
print("reverse list =", b)