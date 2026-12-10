#  Write a program to input any alphabet and check whether it is vowel or consonant.

letter = input("Enter an alphabet: ")

if letter.lower() in "aeiou":
    print("Vowel")
else:
    print("Consonant")