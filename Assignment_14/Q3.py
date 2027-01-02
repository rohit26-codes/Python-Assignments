#  Write a Python program to find all the unique words and 
# count the frequency of occurrence from a given
# list of strings. Use Python set data type.

words = ["apple", "banana", "apple", "orange",
         "banana", "apple", "mango"]

unique_words = set(words)
print("Unique words and their frequency:")

for word in unique_words:
    count = words.count(word)
    print(word, ":", count)