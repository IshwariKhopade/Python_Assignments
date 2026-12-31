"""
WAP which contains 1 function named ChkNum() which accepts 1 parameter as number. 
If number is even it Displays "Even Number" else "Odd Number" on console
"""

def ChkEvenOdd(no):
    if no % 2 == 0:
        return True
    else:
        return False

def main():

    Num = int(input("Enter a Number: "))

    Result = ChkEvenOdd(Num)

    if Result == True:
        print("Even Number")
    else:
        print("Odd Number")


if __name__ == "__main__":
    main()