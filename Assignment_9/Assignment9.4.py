#WAP which accepts 1 number and print cube of that number

def CalculateCube(iNo):
    return iNo * iNo * iNo

def main():

    num = int(input("Enter a Number: "))

    Result = CalculateCube(num)

    print("Cube of ", num, " is ",Result)
    

if __name__ == "__main__":
    main()