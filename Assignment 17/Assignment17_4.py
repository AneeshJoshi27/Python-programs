def SumFactors():
    num = int(input("Enter a number: "))
    sum = 0

    for i in range(1, num + 1):
        if num % i == 0:
            sum = sum + i

    return sum


def main():
    result = SumFactors()
    print("Addition of factors is:", result)


if __name__ == "__main__":
    main()