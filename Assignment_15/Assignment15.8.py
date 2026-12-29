#Write Lamnbda function using filter() which accepts a list of numbers and returns a list of numbers divisible by both 3 and 5
ChkDivisibilty = lambda No : No % 3 == 0 and No % 5 == 0 

def main():

    Data = []

    Num = int(input("Enter Number of Elements: "))

    for i in range(Num):
        element = int(input("Enter Element: "))
        Data.append(element)
    
    print("Elements in List are: ",Data)

    FData = list(filter(ChkDivisibilty, Data))
    print("Elements in Divisible by 3 and 5 : ",FData)


if __name__ == "__main__":
    main()