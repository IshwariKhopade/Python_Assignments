#WAP which accepts 2 Numbers and prints Addition, Subtraction, Multiplication and Division

def Addition(iNo1, iNo2):
    return iNo1 + iNo2

def Subtraction(iNo1, iNo2):
    return iNo1 - iNo2

def Multiplication(iNo1, iNo2):
    return iNo1 * iNo2

def Division(iNo1, iNo2):
    return iNo1 / iNo2
  

def main():

    Num1 = int(input("Enter First Number: "))

    Num2 = int(input("Enter Second Number: "))

    iAdd = Addition(Num1,Num2)
    iSub = Subtraction(Num1,Num2)
    iMul = Multiplication(Num1,Num2)
    iDiv = Division(Num1,Num2)

    print("Addition = ", iAdd)
    print("Subtraction = ", iSub)
    print("Multiplication = ", iMul)
    print("Division = ", iDiv)

if __name__ == "__main__":
    main()