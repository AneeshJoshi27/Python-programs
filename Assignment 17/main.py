from Arithmetic import *

def main():
    No1 = int(input("Enter first number: "))
    No2 = int(input("Enter second number: "))

    print("Addition:", Add(No1, No2))
    print("Subtraction:", Sub(No1, No2))
    print("Multiplication:", Mult(No1, No2))
    print("Division:", Div(No1, No2))


if __name__ == "__main__":
    main()