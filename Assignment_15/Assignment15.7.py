#Write Lamnbda function using filter() which accepts a list of String and returns list of String having length greater than 5
StringLen = lambda str : len(str) > 5

def main():

    Data = []

    str = int(input("Enter Number of Strings: "))

    for i in range(str):
        String = input("Enter String: ")
        Data.append(String)
    
    print("Strings in List are: ",Data)

    FData = list(filter(StringLen, Data))
    print("String in List having Length greater that 5: ", FData)


if __name__ == "__main__":
    main()