# Python Program to Count the Number of Vowels in a String
String = "education"
count = 0
for i in String:
    if i in "aeiouAEIOU":
        count = count + 1
print("Number of vowels:", count)