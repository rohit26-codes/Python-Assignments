#  Write a program to reverse three-digit number.

n = int(input("Enter a three-digit number: "))

a = n // 100
b = (n // 10) % 10
c = n % 10

reverse = c * 100 + b * 10 + a

print("Reverse number =", reverse)
