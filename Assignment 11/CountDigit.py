def CountDigit():
    No = int(input("Enter a number :"))
    count = 0

    while No > 0:
        No = No //10 #remove last digit
        count = count + 1 #increment count

    print("Total digits are :",count)

CountDigit()