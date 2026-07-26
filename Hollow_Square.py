number1 = int(input("Enter a number: "))

for counter1 in range(number1):
    for counter2 in range(number1):
        if counter1 == 0 or counter1 == (number1 - 1):
            print("*", end = "\t")
        else:
            if counter2 == 0 or counter2 == (number1 - 1):
                print("*", end="\t")
            else:
                print(" ", end="\t")
    print()