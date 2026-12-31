#WAP which accepts N Numbers from user and store it into list. Return Maximum Number from that list
 
def Maximum(List1):
    Max = List1[0]
    
    for i in List1:
        if i > Max:
            Max = i

    return Max

def main():

    Data = []

    Num = int(input("Enter Number of Elements: "))

    for i in range(Num):
        element = int(input("Enter Element: "))
        Data.append(element)
    
    print("Elements in List are: ",Data)

    Result = Maximum(Data)
    print("Maximum Number from list is: ", Result)


if __name__ == "__main__":
    main()