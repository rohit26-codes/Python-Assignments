# Python Program to Calculate the Number of Words and 
# the Number of Characters Present in a String
String = "Python is easy"

words = String.split()
print("Number of words:", len(words))

count = 0
for i in String:
    count = count + 1
print("Number of characters:", count)

