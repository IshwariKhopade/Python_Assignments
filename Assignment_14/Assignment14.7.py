#Write Lambda function which accept 1 number and return True if number is divisible by 5

ChkDivisibility = lambda No1: True if No1 % 5 == 0 else False

def main():
    num = int(input("Enter a number : "))

    result = ChkDivisibility(num)
    if (result == True):
        print("Number is Divisible by 5")
    else:
        print("Number is not Divisible by 5")
    

if __name__ == "__main__":
    main()