# Write a program to find maximum and minimum element in a list.
li = [10, 50, 20, 5, 40]

maximum = li[0]
minimum = li[0]

for i in li:
    if i > maximum:
        maximum = i
    if i < minimum:
        minimum = i

print("Maximum =", maximum)
print("Minimum =", minimum)