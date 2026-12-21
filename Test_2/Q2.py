# Write a program to accept 3 digit number. If first digit is double of second digit and half of
# third digit then display “Yes, you have done it”, otherwise display “Please try next time”.
# Eg : - 428 , 214 etc.
num = int(input("Enter 3 digit number: "))

a = num // 100
b = (num // 10) % 10
c = num % 10

if a == 2 * b and c == 2 * a:
    print("Yes, you have done it")

else:
    print("Please try next time")