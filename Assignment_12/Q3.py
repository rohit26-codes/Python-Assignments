# Python Program to Detect if Two Strings are Anagrams
String1 = "listen"
String2 = "silent"

if sorted(String1) == sorted(String2):
    print("Strings are Anagrams")
else:
    print("Strings are not Anagrams")