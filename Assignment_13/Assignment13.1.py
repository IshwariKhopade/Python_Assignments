#WAP which accepts 1 Number and checks whether it is prime or not

def ChkPrime(iNo):
    divisor = 0

    if(iNo <= 1):
        return False
        
    for i in range(1, iNo+1, 1):
        if(iNo % i == 0):
            divisor = divisor+1
        
    if (divisor > 2):
        return False
    else:
        return True

  

def main():

    Num = int(input("Enter a Number: "))

    Result = ChkPrime(Num)

    if(Result == True):
        print(Num," is a Prime Number")
    else:
        print(Num," is not a Prime Number")

if __name__ == "__main__":
    main()