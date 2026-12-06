# Program to Find the Roots of a Quadratic Equation
import math


a = float(input("Enter a: "))
b = float(input("Enter b: "))
c = float(input("Enter c: "))

d = b**2 - 4*a*c

if d > 0:
    root1 = (-b + math.sqrt(d)) / (2*a)
    root2 = (-b - math.sqrt(d)) / (2*a)

    print("Roots are :", root1,"and", root2)

elif d == 0:
    root = -b / (2*a)
    print("Both roots are:", root)

else:
    real = -b / (2*a)
    imaginary, = math.sqrt(-d) /(2*a)
    print("Root are:", real, "+", imaginary, "i")
    print("and", real, "-", imaginary, "i")
