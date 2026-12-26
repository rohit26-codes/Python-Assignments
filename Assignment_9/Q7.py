# Write a program to find sum of digits using recursion.
def sum(n):
    if n == 0:
        return 0
    else:
        return n % 10 + sum(n // 10)
n = int(input("Enter a number: "))
result = sum(n)
print("Sum of digit =", result)