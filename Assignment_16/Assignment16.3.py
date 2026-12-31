#WAP which accepts N Numbers from user and store it into list. Return Minimum Number from that list

def Minimum(List1):
    Min = List1[0]

    for i in List1:
        if i < Min:
            Min = i

    return Min

def main():

    Data = []

    Num = int(input("Enter Number of Elements: "))

    for i in range(Num):
        element = int(input("Enter Element: "))
        Data.append(element)
    
    print("Elements in List are: ",Data)

    Result = Minimum(Data)
    print("Minimum Number from List is: ", Result)


if __name__ == "__main__":
    main()