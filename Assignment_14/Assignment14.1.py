#Write Lambda function which accept 1 number and return square of that number

square = lambda no : no*no

def main():
    num1 = int(input("Enter a number : "))

    result = square(num1)

    print(f"Square of {num1} is: {result}")

if __name__ == "__main__":
    main()