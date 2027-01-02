def CountDigits():
    num = int(input("Enter a number: "))
    count = 0

    while num != 0:
        num = num // 10
        count = count + 1

    return count


def main():
    result = CountDigits()
    print("Number of digits:", result)


if __name__ == "__main__":
    main()