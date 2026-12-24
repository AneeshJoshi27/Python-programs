def ChkSum():
    No = int(input("Enter a number :"))
    sum = 0

    while No > 0:
        Digit = No % 10 #extract last digit
        sum = sum + Digit #add digit to sum
        No = No //10 #remove last digit

    print("Sum of Digits :", sum)

ChkSum()