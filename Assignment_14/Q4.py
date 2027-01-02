# Write a Python program that finds all pairs of elements in a list whose
# sum is equal to a given value.
numbers = [2, 4, 3, 5, 7, 8, 1]
target = 9

print("Pairs whose sum is equal to", target, ":")

for i in range(len(numbers)):
    for j in range(i + 1, len(numbers)):
        if numbers[i] + numbers[j] == target:
            print(numbers[i], numbers[j])