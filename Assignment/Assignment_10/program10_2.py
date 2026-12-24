######################################################
##
##  Name : Vivek Vilas Limbore
##  Problem : Write a program which accepts one 
##            number and prints factorial of
##            that number.
##
######################################################
##
##  Input : 5
##  Output : 120
##
######################################################
def Factorial(No):
    iFact = 1

    for i in range(1, No + 1):
        iFact = iFact * i

    
    return iFact


def main():
    Value = int(input("Enter number : "))
    iRet = Factorial(Value)
    
    print("Factorial is : ", iRet)

if __name__ == "__main__":
    main()