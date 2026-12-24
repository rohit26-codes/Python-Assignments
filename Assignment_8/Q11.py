# WAP to check if a given number is Armstrong number or not. For
# each task create separate functions.
def armstrong(n):
    original = n 
    total = 0
    power = len(str(n))

    while n > 0:
        digit = n % 10
        total = total + digit ** power
        n = n // 10

    if original == total:
          print("Number is Armstrong")
    else:
           print("Number is not Armstrong")

num = int(input("Enter a number: "))           
armstrong(num)