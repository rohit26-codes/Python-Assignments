# Python Program to count the occurrences of ach word in a string.

String = "python is easy and python is interesting"
Words = String.split()

for i in Words:
    print(i, ":", Words.count(i))
