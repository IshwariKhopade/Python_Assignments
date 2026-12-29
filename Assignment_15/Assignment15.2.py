#Write Lamnbda function using filter() which accepts a list of numbers and returns a list of even numbers
EvenNum = lambda No : No % 2 == 0

def main():

    Data = []

    Num = int(input("Enter Number of Elements: "))

    for i in range(Num):
        element = int(input("Enter Element: "))
        Data.append(element)
    
    print("Elements in List are: ",Data)

    FData = list(filter(EvenNum, Data))
    print("Even Elements in List: ",FData)


if __name__ == "__main__":
    main()