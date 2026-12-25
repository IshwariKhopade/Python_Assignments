#WAP which accepts radius of circle and print area of that circle

def CircleArea(iRad):
    PI = 3.14
    
    return PI * iRad * iRad
  

def main():

    Radius = float(input("Enter Radius of Circle: "))

    Result = CircleArea(Radius)

    print("Area of Circle is : ", Result)


if __name__ == "__main__":
    main()