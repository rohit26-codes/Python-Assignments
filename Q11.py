amount = int(input("Enter amount:"))

notes = [500, 200, 100, 50, 20, 10, 5, 1]
count = 0

for note in notes:
    count += amount // note
    amount = amount % note 

    print("Minimum number of notes =", count)