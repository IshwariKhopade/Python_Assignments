#Write Lamnbda function using filter() which accepts a list of numbers and returns product of all elements
from functools import reduce

Product = lambda A, B : A * B

def main():

    Data = []

    Num = int(input("Enter Number of Elements: "))

    for i in range(Num):
        element = int(input("Enter Element: "))
        Data.append(element)
    
    print("Elements in List are: ",Data)

    RData = reduce(Product, Data)
    print("Product of Elements : ",RData)


if __name__ == "__main__":
    main()