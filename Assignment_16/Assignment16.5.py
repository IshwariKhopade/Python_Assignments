"""
WAP which accepts N Numbers from user and store it into list.Return Addition of all Prime Nums from that List
Main Python file accepts N Numbers from user and pass each Number to ChkPrime() function which is part of our 
user defined module name as MarvellousNum.Name of the function from main python file should be ListPrime()
"""

import MarvellousNum

def ListPrime():

    Data = []
    Sum = 0

    Num = int(input("Enter Number of Elements: "))

    for i in range(Num):
        element = int(input("Enter Element: "))
        Data.append(element)

    for i in Data:
        if MarvellousNum.ChkPrime(i):
            Sum += i
        
    print("Additon of Prime Numbers From List: ", Sum)

def main():
    ListPrime()    


if __name__ == "__main__":
    main()