#WAP which accepts 1 number and prints Multiplication table of that number

def MultiplicationTable(iNo):
    for i in range(1,11,1):
        print(iNo," x ", i, " = ",iNo * i)
    

def main():

    num = int(input("Enter a Number: "))

    MultiplicationTable(num)
    

if __name__ == "__main__":
    main()