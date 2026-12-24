#WAP which contains ChkGreater() that accepts 2 numbers and print greater number
def ChkGreater(iNo1, iNo2):
    if(iNo1 > iNo2):
        return True
    else:
        return False

def main():

    num1 = int(input("Enter 1st Number: "))

    num2 = int(input("Enter 2nd Number: "))

    Result = ChkGreater(num1, num2)

    if(Result == True):
        print("Greater Number is: ",num1)
    else:
        print("Greater Number is: ",num2)
    

if __name__ == "__main__":
    main()