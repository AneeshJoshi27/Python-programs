def ChkPerfect():
    No = int(input("Enter a number: "))
    Sum = 0

    for i in range(1, No):
        if No % i == 0:
            Sum = Sum + i

    if Sum == No:
        print("Perfect Number")
    else:
        print("Not a Perfect Number")

if __name__ == "__main__":
    ChkPerfect()