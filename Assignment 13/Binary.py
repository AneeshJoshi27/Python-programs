def DisplayBinary():
    No = int(input("Enter a number: "))

    Binary = bin(No)

    print("Binary equivalent:", Binary[2:])

if __name__ == "__main__":
    DisplayBinary()