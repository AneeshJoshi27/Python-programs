def Factorial():
    No = int(input("Enter Number :"))
    result = 1 

    for i in range(1, No + 1):
        result = result * i 

        print("Factorial is :", result)

Factorial()
