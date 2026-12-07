# Write a program to find the area and perimeter of following figure (Accept the
# length, breadth and radius from user:

l = float(input("Enter length: "))
b = float(input("Enter breadth: "))
r = float(input("Enter radius: "))

area = (l * b) + (3.14 * r * r / 2)
perimeter = l + b + b + (3.14 * r)

print("Area of figure =", area)
print("Perimeter of figure =", perimeter)