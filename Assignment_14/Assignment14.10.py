#Write Lambda function which accept 3 number and return largest number

ChkLargest = lambda No1, No2, No3: No1 if No1 > No2 and No1 > No3 else No2 if No2 > No1 and No2 > No3 else No3

#wrote this function to help in conversion to lambda
'''def ChkLargest(No1, No2, No3):
    if No1> No2 and No1> No3:
        print(No1)
    elif No2>No1 and No2>No3:
        print(No3)
    else:
        print(No3)
'''
    

def main():
    num1 = int(input("Enter First number : "))
    num2 = int(input("Enter Second number : "))
    num3 = int(input("Enter Third number : "))

    result = ChkLargest(num1,num2, num3)

    print("Largest Number is: ", result)
    

if __name__ == "__main__":
    main()