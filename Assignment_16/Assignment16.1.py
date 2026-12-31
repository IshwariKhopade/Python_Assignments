#WAP which accepts N Numbers from user and store it into list. Return Addition of all elements from that list

def Addition(List1):
    Sum = 0
    for i in List1:
        Sum = Sum + i
    
    return Sum

def main():

    Data = []

    Num = int(input("Enter Number of Elements: "))

    for i in range(Num):
        element = int(input("Enter Element: "))
        Data.append(element)
    
    print("Elements in List are: ",Data)

    Result = Addition(Data)
    print("Additon of all elements from list is: ", Result)


if __name__ == "__main__":
    main()