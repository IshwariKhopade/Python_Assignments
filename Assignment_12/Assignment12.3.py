#WAP which accepts a number and check whether that number is perfect Number or Not

def ChkPerfect(iNo):
    sum = 0

    for i in range(1, iNo, 1):
        if(iNo % i == 0):
            sum = sum + i

    if(sum == iNo):
        return True
  

def main():

    Num = int(input("Enter a Number: "))

    Result = ChkPerfect(Num)

    if(Result == True):
        print("Number is a Perfect Number")


if __name__ == "__main__":
    main()