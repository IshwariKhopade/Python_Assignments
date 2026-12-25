#WAP which accepts 1 number and prints sum of digits

def Digits(iNo):
    Digit = 0
    Sum = 0

    while(iNo > 0):
        Digit = iNo % 10
        Sum = Sum + Digit
        iNo = iNo // 10
    
    return Sum
        

def main():

    Num = int(input("Enter a Number: "))

    Result = Digits(Num)

    print("Sum of Digits: ", Result)


if __name__ == "__main__":
    main()