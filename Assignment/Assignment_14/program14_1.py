######################################################
##
##  Name : Vivek Vilas Limbore
##  Problem : Write a lambda function which accept one
##            number and return square of that number.
##
######################################################
##
##  Input : 4
##  Output : 16
##
######################################################
Square = lambda No: No**2
    

def main():
    No = int(input("Enter number : "))
    
    Ans = Square(No)
    
    print("Square is : ", Ans)

if __name__ == "__main__":
    main()