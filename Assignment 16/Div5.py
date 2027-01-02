def ChkNum():
    num = int(input("Enter a number: "))

    if num % 5 == 0:
        return True
    else:
        return False


result = ChkNum()
print(result)
