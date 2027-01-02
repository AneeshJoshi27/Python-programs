def Display():
    num = int(input("Enter a number: "))
    i = 1 #row counting from 1

    while i <= num:
        for j in range(1, num + 1):
            print(j, end=" ")
        print()
        i = i + 1


def main():
    Display()


if __name__ == "__main__":
    main()