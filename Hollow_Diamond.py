number1 = int(input("Enter a number: "))
sum = 0

for counter1 in range(number1):
    for counter2 in range (number1):
        if (number1 // 2) - sum == (number1 // 2) + sum:
            if (number1 // 2) == counter2:
                print("*", end=" ")
            else:
                print("", end=" ")
        else:
            if (number1 // 2) - sum == counter2:
                print("*", end=" ")
            elif (number1 // 2) + sum == counter2:
                print("*", end=" ")
            else:
                print("", end=" ")
    if counter1 >= number1 // 2:
        sum -= 1
    else:
        sum  += 1
    print()
