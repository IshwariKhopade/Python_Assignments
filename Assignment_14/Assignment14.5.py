#Write Lambda function which accept 1 number and return True if number is Even otherwise return False

ChkEven = lambda No1: True if No1 % 2 == 0 else False

def main():
    num = int(input("Enter a number : "))

    result = ChkEven(num)
    if (result == True):
        print("Number is Even")
    else:
        print("Number is Odd")
    

if __name__ == "__main__":
    main()