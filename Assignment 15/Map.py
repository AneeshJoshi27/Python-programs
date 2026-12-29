Square = lambda No : No * No

def Square(No):
    return No * No

def main():
    Data = [1,2,3,4,5,6,]

    MData = list(map(Square,Data))

    print("Data After Map :", MData)

    
if __name__ == "__main__":
    main()