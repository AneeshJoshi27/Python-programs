def Reverse():
    No = int(input("Enter a number :"))
    rev = 0

    while No > 0:
        Digit = No % 10 #extract last digit
        rev = (rev * 10) + Digit #add digit to reverse number
        No = No //10 #remove last digit

    print ("Reverse Order is :", rev)

Reverse()