#  Input 5 subject marks from user and display grade(eg.First class,Second class ..)

m1 = float(input("Enter first subject marks: "))
m2 = float(input("Enter second subject marks: "))
m3 = float(input("Enter third subject marks: "))
m4 = float(input("Enter fourth subject marks: "))
m5 = float(input("Enter fifth subject marks: "))

total = m1 + m2 + m3 + m4 + m5
percentage = total / 5

print("Total Marks =", total)
print("percentage =", percentage)

if percentage >= 75:
    print("Distinction")
elif percentage >= 60:
    print("First Class")
elif percentage >= 50:
    print("Second Class")
elif percentage >= 35:
    print("Pass Class")
else:
    print("Fail")
