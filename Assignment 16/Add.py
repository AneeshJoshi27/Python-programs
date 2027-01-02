def Add(num1,num2):
    Result = num1 + num2
    return Result

def main():
    num1 = int(input("Enter first number: "))
    num2 = int(input("Enter second number: "))
    Result = Add(num1,num2)

    print("Addition of two numbers is: ",Result)

if __name__ == "__main__":
    main()