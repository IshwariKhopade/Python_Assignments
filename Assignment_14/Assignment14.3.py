#Write Lambda function which accept 2 number and return maximum number

ChkMaximum = lambda No1, No2: No1 if No1 > No2 else No2

def main():
    num1 = int(input("Enter First number : "))
    num2 = int(input("Enter Second number : "))

    result = ChkMaximum(num1,num2)

    print("Maximum Number is: ", result)
    

if __name__ == "__main__":
    main()