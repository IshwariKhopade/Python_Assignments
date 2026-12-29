#Write Lambda function which accept 2 number and return Multiplication

Multiplication = lambda No1, No2: No1 * No2

def main():
    num1 = int(input("Enter First number : "))
    num2 = int(input("Enter Second number : "))

    result = Multiplication(num1, num2)

    print("Multiplication is: ",result)
    

if __name__ == "__main__":
    main()