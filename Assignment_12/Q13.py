# Python Program to count number of digits and letters in a string.
String = "Python123"

digit = 0
letter = 0
for i in String:
    if i.isdigit():
        digit = digit + 1
    elif i.isalpha():
        letter = letter + 1
print("Number of digits:", digit)
print("Number of letter:", letter)
