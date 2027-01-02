# Write a Python program to remove the intersection of a second set
# with a first set.
set1 = {10, 20, 30, 40, 50}
set2 = {30, 40, 60, 70}

set2.difference_update(set1)

print("First set:", set1)
print("Second ste after removing intersection:", set2)