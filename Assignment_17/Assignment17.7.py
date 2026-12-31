"""
WAP which contains 1 function that accepts 1 number from user and returns true if number is divisibe by 5 
otherwise return false
"""

def ChkDivisibilty(Num):
    if Num == 0:
        return False
        
    if Num % 5 == 0:
        return True
    else:
        return False
    

def main():

    Num = int(input("Enter a Number: "))

    Result = ChkDivisibilty(Num)

    if Result == True:
        print("Number is Divisible by 5")
    elif Result == False:
        print("Number is not Divisible by 5")


if __name__ == "__main__":
    main()