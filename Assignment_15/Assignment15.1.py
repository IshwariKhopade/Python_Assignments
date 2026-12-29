#Write Lamnbda function using map() which accepts a list of numbers and returns a list of square of each number
Square = lambda No : No * No

def main():

    Data = []

    No = int(input("Enter Number of Elements: "))

    for i in range(No):
        element = int(input("Enter Element: "))
        Data.append(element)
    
    print("Elements in List are: ",Data)

    MData = list(map(Square, Data))
    print("Square of each Element in List: ",MData)


if __name__ == "__main__":
    main()