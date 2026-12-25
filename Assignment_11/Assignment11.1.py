#WAP which accepts 1 character and checks whether it is vowel or consonant

def ChkVowel(char):
    if((ord(char) <= 122 and ord(char) >= 97) or (ord(char) <= 90 and ord(char) >= 65)):
        if (char == 'a' or char == 'e'or char == 'i' or char == 'o' or char == 'u' or char == 'A' or char == 'E' or char == 'I' or char == 'O' or char == 'U' ):
            return True
        else:
            return False
    else:
        return -1
   

def main():

    ch = input("Enter a Character: ")

    Result = ChkVowel(ch)

    if(Result == True):
        print("Entered Character is a Vowel")

    elif(Result == False):
        print("Entered Character is a Consonant")
    
    else:
        print("You did not enter a Character, Pls enter a character")
    

if __name__ == "__main__":
    main()