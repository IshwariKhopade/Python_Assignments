#WAP which accepts 1 number and prints reverse of that number

def Reverse(iNo):
    Digit = 0
    rev = 0

    while(iNo > 0):
        Digit = iNo % 10
        rev = rev * 10 + Digit
        iNo = iNo // 10
    
    return rev
        

def main():

    Num = int(input("Enter a Number: "))

    Result = Reverse(Num)

    print("Reverse is: ", Result)


if __name__ == "__main__":
    main()