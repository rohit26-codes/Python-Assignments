# Write a program to check if entered number is a palindrome or not.
def palindrome(n):
    original = n
    rev = 0

    while n > 0:
        digit = n % 10
        rev = rev * 10 + digit
        n = n // 10

    if original == rev:
        print("Number is Palindrome")
    else:
        print("Number is not Palindrome")
    
num = int(input("Enter a number: "))
palindrome(num)