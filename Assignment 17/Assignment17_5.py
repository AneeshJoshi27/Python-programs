def ChkPrime():
    num = int(input("Enter a number: "))
    count = 0

    for i in range(1, num + 1):
        if num % i == 0:
            count = count + 1

    if count == 2:
        return True
    else:
        return False


def main():
    result = ChkPrime()

    if result == True:
        print("It is Prime Number")
    else:
        print("It is Not a Prime Number")


if __name__ == "__main__":
    main()