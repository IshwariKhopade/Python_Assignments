#WAP which accepts 1 number and print square of that number

def CalculateSquare(iNo):
    return iNo * iNo

def main():

    num = int(input("Enter a Number: "))

    Result = CalculateSquare(num)

    print("Square of ", num, " is ",Result)
    

if __name__ == "__main__":
    main()