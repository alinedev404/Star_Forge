number = int(input("Please enter a odd number: "))
high = number - 1
low = 0
col = row = number
mid = number // 2


if number % 2 == 0:
    while number % 2 == 0:
        number = int(input("Please enter a odd number: "))
if not number % 2 == 0:
    for counter1 in range (col):
        for counter2 in range (row):
            if low == counter2 or high == counter2:
                print("*", end="\t")
            else:
                print(" ", end="\t")
        if counter1 >= mid:
            low -= 1
            high += 1
        else:
            low += 1
            high -= 1
        print()
