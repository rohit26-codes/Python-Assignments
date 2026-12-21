# Write a program to solve the following series :
# a. 1! + 2! + 3! + 4! + .....n!
# b. N + N^2 + N^3+N^4 .....+N^N (here ^ means exponent)
# c. Find the sum of a geometric series from 1 to n where the common ratio is 2.
# d. S = a + a2 / 2 + a3 / 3 + ...... + a10 / 10
# e. x - x2/3 + x3/5 - x4/7 + .... to n terms

n = int(input("Enter n: "))
total = 0

for i in range(1, n + 1):
    fact = 1

    for j in range(1, i + 1):
        fact = fact * j

    total = total + fact

print("Sum =", total)


n = int(input("Enter n: "))
total = 0

for i in range(1, n + 1):
    total = total + n ** i

print("Sum =", total)



n = int(input("Enter number of terms: "))
total = 0
term = 1

for i in range(n):
    total = total + term
    term = term * 2

print("Sum =", total)


a = int(input("Enter a: "))
total = 0

for i in range(1, 11):
    total = total + (a ** i) / i

print("Sum =", total)


x = int(input("Enter x: "))
n = int(input("Enter n: "))
total = 0

for i in range(1, n + 1):
    if i % 2 == 0:
        total = total - (x ** i) / (2 * i - 1)
    else:
        total = total + (x ** i) / (2 * i - 1)

print("Sum =", total)