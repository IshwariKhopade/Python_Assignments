#WAP which accepts length and width of rectangle and print area of that rectangle

def RectangleArea(iLen, iWid):
    return iLen * iWid
  

def main():

    Length = float(input("Enter Length of Rectangle: "))
    Width = float(input("Enter Width of Rectangle: "))

    Result = RectangleArea(Length, Width)

    print("Area of Rectangle is : ", Result)


if __name__ == "__main__":
    main()