def sum():
    No = int(input("Enter Number :"))
    Total = 0 #initially total is 0

    for i in range(1, No + 1):
        Total = Total + i #adding each number to total

        print("Sum is :", Total)

sum()