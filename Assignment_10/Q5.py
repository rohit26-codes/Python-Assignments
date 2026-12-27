# Accept a number from user and check if this element is present in the list or
# not. Also tell how many times it is present in the list.
li = [10, 20, 30, 20, 40, 20]
n = int(input("Enter  number: "))
count = 0
for i in li:
    if i == n:
        count = count + 1 
if count > 0:
    print("Element is present")
    print("Count =", count)
else:
    print("Element is not present")