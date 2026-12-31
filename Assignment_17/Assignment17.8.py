"""
WAP which accepts number from user and and print that much number of " * " on screen 
"""
def Display(No):
    i = 1
    while i <= No:
        print("    *   ")
        i += 1

def main():

    Num = int(input("Enter a Number: "))

    Display(Num)
    

if __name__ == "__main__":
    main()