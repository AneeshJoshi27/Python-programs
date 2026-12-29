ChkDiv = lambda No : No % 5 == 0

def main():
    No = int(input("Enter a number: "))

    Ans = ChkDiv(No)

    if Ans == True:
        print("True")

    else:
        print("False")

    return 

if __name__ == "__main__":
    main()