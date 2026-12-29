even = lambda No : No % 2==0 

def main():
    Data = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

    FData = len(list(filter(even, Data)))

    print("Count of even numbers:", FData)

    return

if __name__ == "__main__":
    main()