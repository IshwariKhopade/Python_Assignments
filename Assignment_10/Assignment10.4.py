#WAP which accepts 1 number and prints all even numbers till that Number

def DisplayEven(iNo):
    
    for i in range(1, iNo+1, 1):
        if (i % 2 == 0):
            print(i)
   

def main():

    num = int(input("Enter a Number: "))

    DisplayEven(num)
    

if __name__ == "__main__":
    main()