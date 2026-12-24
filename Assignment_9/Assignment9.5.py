#WAP which accepts 1 number and check whether it is divisible by 3 and 5

def ChkDivisibilty(iNo):
    if((iNo % 3 == 0) and (iNo % 5 == 0)):
        return True
    else:
        False

def main():

    num = int(input("Enter a Number: "))

    Result = ChkDivisibilty(num)

    if(Result == True):
        print("Number is Divisible by 3 and 5")
    else:
        print("Number is not Divisible by 3 and 5")
    

if __name__ == "__main__":
    main()