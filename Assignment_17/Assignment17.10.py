"""
WAP which accepts name from user and Display length of its name
"""

def CountStrLength(name):
    return len(name)

def main():
    Name = input("Enter Name or a String: ")

    Result = CountStrLength(Name)

    print("Length of Name or String is: ", Result)

if __name__ == "__main__":
    main()