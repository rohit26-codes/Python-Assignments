# Write a program to prompt user to enter userid and password. If Id and
# password is incorrect give him chance to re-enter the credentials. Let him try 3
# times. After that program to terminate.
for i in range(1, 4):
    uid = input("Enter User ID: ")
    pwd = input("Enter Password: ")

    if uid == "admin" and pwd == "1234":
        print("Login Successful")
        break
    else:
        print("Invalid User ID or Password")

else:
    print("Program Terminated")