number1 = int(input("Enter a number: "))
mid = ((number1 *2) - 1) // 2
for counter1 in range (number1):
    for counter2 in range (number1 *2 - 1):
        if mid - (mid - counter1) <= counter2 <= mid + (mid - counter1):
            print("*", end = "\t")
        else:
            print(" ", end = "\t")
    print()
