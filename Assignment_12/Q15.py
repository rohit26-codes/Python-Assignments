# Python Program to find larger string without using built-in functions.

String1 = input("Enter first string: ")
String2 = input("Enter second string: ")

count1 = 0
count2 = 0

for i in String1:
    count1 = count1 + 1
for i in String2:
    count2 = count2 + 1

if count1 > count2:
    print("Larger string:", String1)
elif count2 > count1:
    print("Larger string:", String2)
else:
    print("Both strings are equal")