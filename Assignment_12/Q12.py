# Python Program to count number of lowercase characters in a string.
String = "PyThon Programming"
count = 0
for i in String:
   if i.islower():
     count = count + 1
print("Number of lowercase characters:", count)