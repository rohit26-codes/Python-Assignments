# Write a program print following patterns:
for i in range(1, 7):
    for j in range(1, 6):
     if(i == 1 or i == 6 or j == 1 or j == 5):
            print('* ',end=' ')
     else:
            print('  ',end=' ')
    print()

n = 1
for i in range(1, 5):
    for j in range(1, i + 1):
      print(n,end=' ')
      n = n + 1
      
    print()

for i in range(4):
    for j in range(4 - i):
       print(' ', end='')

    num = 1

    for j in range(i + 1):
      print(num, end=' ')
      num = num * (i - j) // (j + 1)
    print()


for i in range(1, 6):
    for j in range(1, i + 1):
      print(chr(64 + j),end=' ')
    print()


for i in range(1, 6):
     for j in range(1, 6- i):
             print(' ', end = ' ')

     for j in range(1, i + 1):
             print('*', end =' ')

     for j in range(1, i):
            print('*', end =' ')
            
     print()


for i in range(1, 6):
    for j in range(5 - i):
        print(' ',end=' ')

    for j in range(1, 2 * i):
        print(j,end=' ')
    print()



for i in range(1, 6):
    for j in range(5 - i):
        print(' ',end=' ')

    for j in range(1, 2 * i):
        print(chr(64 + j),end=' ')
    print()