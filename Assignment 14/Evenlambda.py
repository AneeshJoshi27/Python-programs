ChkEven= lambda No : No % 2 == 0

def main():
    No = int(input("Enter a number: "))
    Ans = ChkEven(No)


    if (ChkEven(No)==True):
        print("True")
    else:

        print("False")

    return 


if __name__== "__main__":
    main()