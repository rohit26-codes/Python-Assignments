# Write a Python program to find the two numbers whose product is
# maximum among all the pairs in a given list of numbers. Use the
# Python set.
numbers = [2, 5, 3, 8, 9, 4]

num_set = set(numbers)
pairs = set()

for i in num_set:
    for j in num_set:
        if i < j:
            pairs.add((i, j))
max_pair = max(pairs, key=lambda x: x[0] * x[1])

print("Two numbers with maximum product:", max_pair)
print("Maximum product:", max_pair[0] * max_pair[1])