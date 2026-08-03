number = int(input("Please enter a number: "))
s = number - 1
col = row = number

for counter1 in range (col):
    for counter2 in range (row):
        if counter1 == 0 or counter1 == number - 1:
            print("z", end="\t")
        else:
            if s == counter2:
                print("z", end="\t")
            else:
                print(" ", end="\t")
    s -= 1
    print()
