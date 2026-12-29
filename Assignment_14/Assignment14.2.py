#Write Lambda function which accept 1 number and return cubes of that number

Cube = lambda no : no * no * no

def main():
    num1 = int(input("Enter a number : "))

    result = Cube(num1)

    print(f"Cube of {num1} is: {result}")

if __name__ == "__main__":
    main()