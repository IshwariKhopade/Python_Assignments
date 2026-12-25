#WAP which accepts 1 Number and prints that many numbers starting from 1

def DisplayNumbers(iNo):
    for i in range(1, iNo+1, 1):
        print(i)
  

def main():

    Num = int(input("Enter a Number: "))

    DisplayNumbers(Num)


if __name__ == "__main__":
    main()