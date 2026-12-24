################################################################
##
##  Name : Vivek Vilas Limbore 
##  Problem : Write a program which contains one function named
##            as Cube() that accepts one number and print
##            Cube.
##
################################################################
##
##  Input : 5
##  Output : 125
##
################################################################
def Cube(Value1):
    Result = 0
    
    Result = Value1 * Value1 * Value1
    
    return Result

def main():
    iRet = 0
    No = int(input("Enter number : "))
    
    iRet = Cube(No)
    print("Cube is : ", iRet)


if __name__ == "__main__":
    main()