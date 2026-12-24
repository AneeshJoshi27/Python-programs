def ChkPrime():
    No = int(input("Enter a number :"))

    if No > 1:
        for i in range(2, No):
            if (No % i) == 0:
                print( "It is not a prime number")
                
            else:
              print( "It is a prime number")


ChkPrime()