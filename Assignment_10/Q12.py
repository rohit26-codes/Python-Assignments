# 12. Write a program to create three lists of numbers, their 
# squares and cubes
a = [2, 3, 4, 5]
square = []
cube = []

for i in a:
    square.append(i * i)
    cube.append(i * i * i)

print("Number =", a)
print("Squares =", square)
print("Cubes =", cube)