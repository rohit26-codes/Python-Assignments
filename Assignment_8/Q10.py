# Write a program to check if entered year is a leap year or not.
def leap_year(year):
    if (year % 400 == 0) or (year % 4 == 0 and year % 100 != 0):
      print("Year is a Leap Year")
    else:
     print("Year is not a Lear Year")

year = int(input("Enter year: "))
leap_year(year)