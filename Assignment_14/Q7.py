# Given two sets of numbers, write a Python program to find the missing
# numbers in the second set as compared to the first and vice versa.
# Use the Python set.
set1 = {1, 2, 3, 4, 5, 6}
set2 = {2, 3, 5, 7, 8}
missing_in_set1 = set1 - set2
missing_in_set2 = set2 - set1
print("Numbers missing in second set:", missing_in_set2)
print("Numbers missing in first set:", missing_in_set1)