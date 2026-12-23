# Write a program print following patterns:
n = 5
for i in range(1, n + 1):
    print(" " * (n - i), end="")
    print("*", end="")

    if i > 1:
        print(" " * (2 * i - 3), end="")
        print("*", end="")
    print()

for i in range(n, 0, -1):
    print(" " * (n - i), end="")
    print("*", end="")

    if i > 1:
        print(" " * (2 * i - 3), end="")
        print("*", end="")
    print()


for i in range(1, 6):
    for j in range(1, i + 1):
        print('*', end = ' ')
    print()

for i in range(1, 5):
    for j in range(1, 6 - i):
            print('*', end =' ')
    print()



for i in range(1, 6):
    for j in range(1, i + 1):
        if(i == 1 or i == 5):
            print(j,end=' ')
        elif j == 1 or j == i:
            print(j,end=' ')
        else:
            print(' ',end=' ')
    print()

n = 5
for i in range(1, n + 1):
    for j in range(n - i):
        print(" ", end=" ")

    for j in range(i):
        print(i + j, end=" ")

    for j in range(i - 2, -1, -1):
        print(i + j, end=" ")

    print()


for i in range(1, 6):
    for j in range(1, 10):
        if i + j == 6:
            print("1", end=" ")
        elif i == j - 4 and i > 1:
            print(i, end=" ")
        elif i == 5 and j % 2 == 1:
            print(j // 2 + 1, end=" ")
        else:
            print(" ", end=" ")
    print()


n = 5
for i in range(1, n + 1):
    if i == 1:
        print("1 2 3 4 5")
    elif i == 5:
        print(5)
    else:
        print(i, end="")
        print(" " * (2 * (n - i) - 1), end="")
        print(5)

n = 5
for i in range(1, n + 1):
    for j in range(n - i):
        print(" ", end=" ")

    for j in range(1, i + 1):
        print(j, end=" ")

    for j in range(i - 1, 0, -1):
        print(j, end=" ")

    print()

k = 7
for i in range(1, 6):
   for j in range(1, i + 1):
        print(j,end=' ')

   for j in range(1, k + 1):
       print(' ',end=' ')
   k -=2

   for j in range(i, 0,-1):
      if(i != 5 or j != 5):
       print(j,end=' ')     
   print()


