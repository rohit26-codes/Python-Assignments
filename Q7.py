# Write a program to check if user has entered correct userid and password.

userid = input("Enter user ID: ")
password = input("Enter password: ")

if userid == "Rohit" and password == "8573":
    print("Login successful")
else:
    print("Invalid user ID or password")