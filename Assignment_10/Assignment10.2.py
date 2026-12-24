#WAP which accepts 1 number and prints Sum of first N natural Numbers

def NaturalSum(iNo):
    sum = 0

    for i in range(1, iNo+1, 1):
        sum = sum + i

    print(sum)
    

def main():

    num = int(input("Enter a Number: "))

    NaturalSum(num)
    

if __name__ == "__main__":
    main()