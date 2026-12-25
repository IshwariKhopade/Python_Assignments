#WAP which accepts 1 Number and prints its factors

def DisplayFactors(iNo):
    for i in range(1, iNo+1, 1):
        if(iNo % i == 0):
            print(i)
  

def main():

    Num = int(input("Enter a Number: "))

    DisplayFactors(Num)


if __name__ == "__main__":
    main()