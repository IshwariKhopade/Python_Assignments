#WAP which accepts 1 Number and prints Count of digits in that number

def CountDigits(iNo):
    count = 0

    while(iNo > 0):
        iNo = iNo // 10
        count = count + 1
        
 
    return count
        

def main():

    Num = int(input("Enter a Number: "))

    Result = CountDigits(Num)

    print("Count of Digits = ", Result)

if __name__ == "__main__":
    main()