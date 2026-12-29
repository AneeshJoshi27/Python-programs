from functools import reduce

Greater = lambda No1,No2 : No1 if No1 > No2 else No2

def main():
    Data = [10,20,30,40,50,60]
    print("Input data :", Data)

    RData = reduce(Greater,Data)

    print("Data after reduce :", RData)

if __name__=="__main__":
    main()