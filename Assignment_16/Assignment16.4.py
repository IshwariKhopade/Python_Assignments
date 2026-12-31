"""
WAP which accepts N Numbers from user and store it into list. 
Accept 1 another number from user and return frequency of that number from list
"""

def ChkFreq(List1, no):
    count = 0

    for i in List1:
        if i == no:
            count += 1

    return count


def main():

    Data = []

    Num = int(input("Enter Number of Elements: "))

    for i in range(Num):
        element = int(input("Enter Element: "))
        Data.append(element)

    No = int(input("Enter A number to Check its Frequency in the List: "))

    Result = ChkFreq(Data, No)

    print(f"Frequency of {No} in List is: {Result}")


if __name__ == "__main__":
    main()