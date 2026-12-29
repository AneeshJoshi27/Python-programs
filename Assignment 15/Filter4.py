Div = lambda No : No % 3 == 0 and No % 5 == 0

def main():
    Data = [10, 15, 20, 30, 45, 50, 60, 75]

    FData = list(filter(Div, Data))

    print("Number Divisible by both 3 and 5 are :", FData)

    return

if __name__ == "__main__":
    main()