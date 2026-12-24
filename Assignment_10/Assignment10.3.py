#WAP which accepts 1 number and prints Factorial of that Number

def Factorial(iNo):
    fact = 1

    for i in range(1, iNo+1, 1):
        fact = fact * i

    print(fact)
    

def main():

    num = int(input("Enter a Number: "))

    Factorial(num)
    

if __name__ == "__main__":
    main()