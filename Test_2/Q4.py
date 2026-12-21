# Write a program to calculate the total cost of painting. The interior of building with four
# equal sized walls.
l = float(input("Enter length: "))
b = float(input("Enter breadth: "))
h = float(input("Enter height: "))

rate = float(input("Enter painting rate: "))

area = 2 * h * (l + b)
cost = area * rate

print("Total Area =", area)
print("Painting Cost =", cost)
