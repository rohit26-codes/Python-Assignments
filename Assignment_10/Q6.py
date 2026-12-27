# Write a program to remove duplicates from the list.
li = [10, 20, 10, 30, 20, 40]
li2 = []
for i in li:
    found = False

    for j in li2:
        if i == j:
            found = True

    if found == False:
        li2.append(i)
print("List after removing duplicates =", li2)