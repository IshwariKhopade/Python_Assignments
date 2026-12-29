#Write Lambda function which accept 1 number and return True if number is odd otherwise return False

ChkOdd = lambda No1: False if No1 % 2 == 0 else True

def main():
    num = int(input("Enter a number : "))

    result = ChkOdd(num)
    if (result == True):
        print("Number is Odd")
    else:
        print("Number is Even")
    

if __name__ == "__main__":
    main()