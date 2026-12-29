greater = lambda str: len(str) > 5

def main():
    Data = ["Python","Java","C","C++","JavaScript"]
    print("Input data :", Data)

    FData = list(filter(greater,Data))

    print("Data after filter :", FData)

if __name__=="__main__":
    main()