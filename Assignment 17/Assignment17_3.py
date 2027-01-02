def Factorial():
    num = int(input("Enter a number: "))
    fact = 1

    for i in range(1, num + 1):
        fact = fact * i

    return fact


def main():
    result = Factorial()
    print("Factorial is:", result)


if __name__ == "__main__":
    main()