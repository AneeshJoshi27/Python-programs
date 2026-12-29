from functools import reduce
pdt = lambda No1,No2 : No1 * No2

def main():
    Data = [1, 2, 3, 4, 5]

    print("Input Data is :", Data)

    RData = reduce(pdt, Data)

    print("Product is:", RData)

    return

if __name__ == "__main__":
    main()