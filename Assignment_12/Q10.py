# Python Program to Take in Two Strings and Display the Larger String
# without Using Built-in Functions
String1 = "Python"
String2 = "Programming"
count1 = 0 
count2 = 0
for i in String1:
    count1 = count1 + 1
for i in String2:
    count2 = count2 + 1
if count1 > count2:
    print("Largest string:", String1)
elif count2 > count1:
    print("Largest String:", String2)
else:
    print("Both strings are equal")