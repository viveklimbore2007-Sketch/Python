################################################################
##
##  Name : Vivek Vilas Limbore 
##  Problem : Write a program which contains one function named
##            as Check() that accepts one number and checks if
##            number is divisible by 3 and 5.
##
################################################################
##
##  Input : 15
##  Output : 3 and 5
##
################################################################
def Divisible(Value1):
    Result = 0
    
    if((Value1 % 3) == 0 and (Value1 % 5) == 0):
        print("Number is divisible by 3 and 5")
    else : 
        print("Number is not Divisible 3 and 5")

def main():
    iRet = 0
    No = int(input("Enter number : "))

    Divisible(No)

if __name__ == "__main__":
    main()