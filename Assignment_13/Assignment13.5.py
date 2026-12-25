#WAP which accepts 1 number and check whether Number is Palindrome or not

def Palindrome(iNo):
    Digit = 0
    rev = 0

    while(iNo > 0):
        Digit = iNo % 10
        rev = rev * 10 + Digit
        iNo = iNo // 10
    
    return rev
        

def main():

    Num = int(input("Enter a Number: "))

    Result = Palindrome(Num)

    if(Result == Num):
        print("Number is a Palindrome Number")
    else:
        print("Number is not a Palindrome Number")


if __name__ == "__main__":
    main()