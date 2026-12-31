"""
WAP which display first 10 even numbers on screen
"""
def DisplayEven():
    count = 0
    Num = 1
    while(count < 10):
        if Num % 2 == 0:
            print(Num)
            count += 1
        
        Num  += 1
        
def main():

    print("First 10 Even Numbers: ")
    DisplayEven()
    

if __name__ == "__main__":
    main()