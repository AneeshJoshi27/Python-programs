def Divisible():
    No = int(input("Enter Number: "))

    if (No % 3 == 0) and (No % 5 == 0):
        print("It is divisible by both 3 and 5")
    else:
        print("It is not divisible by both 3 and 5")

Divisible()