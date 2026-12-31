"""
WAP which contains 1 function named Add() which accepts 2 numbers from user and return Additon of that 2 numbers 
"""

def Add(A, B):
    return A + B

def main():
    Num1 = int(input("Enter 1st Number: "))
    Num2 = int(input("Enter 2nd Number: "))

    Result = Add(Num1, Num2)

    print("Addition is: ", Result)
    


if __name__ == "__main__":
    main()