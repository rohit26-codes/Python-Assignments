# Calculate the cost of painting the following building’s walls (both interior and
# exterior). You need to accept area (one wall) and cost of both interior and exterior wall.
# (Note: 1. Below diagram is of two joint rooms.
# 2. It is upper view of building.)

a = float(input("Enter area of one wall: "))
i = float(input("Enter interior painting cost per unit: "))
e = float(input("Enter exterior painting cost per unit: "))

interior = 7 * a * i
exterior = 6 * a * e

print("Interior painting cost =", interior)
print("Exterior painting cost =", exterior)
print("Total painting cost =", interior + exterior)