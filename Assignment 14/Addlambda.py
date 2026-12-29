Add = lambda No1, No2: No1 + No2

def main():
    No1 = int(input("Enter first number: "))
    No2 = int(input("Enter second number: "))

    Ans = Add(No1, No2)

    print("Addition is:", Ans)

    return

if __name__ == "__main__":
    main()