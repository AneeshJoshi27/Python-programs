def SumDigits():
    num = int(input("Enter a number: "))
    sum = 0

    while num != 0:
        digit = num % 10 #extracts the last digit 
        sum = sum + digit
        num = num // 10 #removes the last digit 

    return sum


def main():
    result = SumDigits()
    print("Addition of digits:", result)


if __name__ == "__main__":
    main()