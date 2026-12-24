def Palindrome(): #Numeber which is same in forward and backward is called palindrome.
    No = int(input("Enter a number :"))
    Value = No
    rev = 0

    while No > 0:
        Digit = No % 10 #extract last digit
        rev = (rev * 10) + Digit #add digit to reverse number
        No = No //10 #remove last digit

    if Value == rev:
        print("It is a Palindrome Number")
    else:
        print("It is not a Palindrome Number")
    

Palindrome()

if __name__ == "__main__":
    Palindrome()