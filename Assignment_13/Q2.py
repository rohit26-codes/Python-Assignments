# Python Program to Concatenate Two Dictionaries Into One

num1 = {1: "Apple", 2: "Banana"}
num2 = {3: "Mango", 4: "Orange"}

result = {**num1, **num2}
print(result)