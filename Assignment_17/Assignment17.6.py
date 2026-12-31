"""
WAP which accepts num from user and chk whether that num is positive or nagative or zero 
"""
def ChkNum(Num):
    if Num == 0:
        return 0
    elif Num > 0:
        return 1
    else:
        return -1
    

def main():

    Num = int(input("Enter a Number: "))

    Result = ChkNum(Num)

    if Result == 0:
        print("Number is Zero")
    elif Result == 1:
        print("Number is Positive")
    elif Result == -1:
        print("Number is Negative")


if __name__ == "__main__":
    main()