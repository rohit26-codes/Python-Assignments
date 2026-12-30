# Write a program to print list after removing even numbers.

numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10] 
result = []
for n in numbers:
    if n % 2 != 0:
        result.remove(x)
print(result)