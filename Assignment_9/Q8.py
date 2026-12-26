# Write a program to check whether a number is prime or not using recursion.
def prime(n, i):
    if n <= 1:
        return True
    if i == n:
        return True
    if n % i == 0:
        return False
    return prime(n, i+1)
n = int(input("Enter a number: "))
if prime(n, 2):
    print("prime Number")
else:
    print("Not Prime Number")
