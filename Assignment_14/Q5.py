# Write a Python program to find the longest common prefix of all
# strings. Use the Python set.
words = ["flower", "flow", 'flight']
shortest = min(words, key=len)
prefix = ""
for i in range(len(shortest)):
    chars = set(word[i] for word in words)

    if len(chars) == 1:
        prefix += shortest[i]
    else:
        break

print("Longest common prefix:", prefix)