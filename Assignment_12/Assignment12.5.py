#WAP which accepts marks and display Grade

def DisplayGrade(iMarks):
    if(iMarks >= 75):
        print("Distinction")
    elif (iMarks >= 60 and iMarks < 75):
        print("First Class")
    elif (iMarks >= 50 and iMarks < 60):
        print("Second Class")
    else:
        print("Fail")
    
  

def main():

    Marks = float(input("Enter your Marks: "))

    DisplayGrade(Marks)


if __name__ == "__main__":
    main()