#Write Lamnbda function using reduce() which accepts a list of numbers and returns Minimum numbers
from functools import reduce

Minimum = lambda A, B : A if A < B else B

def main():

    Data = []

    Num = int(input("Enter Number of Elements: "))

    for i in range(Num):
        element = int(input("Enter Element: "))
        Data.append(element)
    
    print("Elements in List are: ",Data)

    RData = reduce(Minimum, Data)
    print("Minimum element from List: ",RData)


if __name__ == "__main__":
    main()