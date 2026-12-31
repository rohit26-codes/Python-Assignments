# Python Program to Form a New String where the First Character and
# the Last Character have been Exchanged

String = "Python"
Result = String[-1] + String[1:-1] + String[0]
print(Result)