#Write Lambda function which accept 2 number and return minimum number

ChkMinimum = lambda No1, No2: No1 if No1 < No2 else No2

def main():
    num1 = int(input("Enter First number : "))
    num2 = int(input("Enter Second number : "))

    result = ChkMinimum(num1,num2)

    print("Minimum Number is: ", result)
    

if __name__ == "__main__":
    main()