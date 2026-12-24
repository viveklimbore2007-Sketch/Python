################################################################
##
##  Name : Vivek Vilas Limbore 
##  Problem : Write a program which contains one function named
##            as Square() that accepts one number and print
##            Square.
##
################################################################
##
##  Input : 5
##  Output : 25
##
################################################################
def Square(Value1):
    Result = 0
    
    Result = Value1 * Value1
    
    return Result

def main():
    iRet = 0
    No = int(input("Enter number : "))
    
    iRet = Square(No)
    print("Square is : ", iRet)


if __name__ == "__main__":
    main()