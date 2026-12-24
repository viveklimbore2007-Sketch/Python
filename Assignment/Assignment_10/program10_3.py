######################################################
##
##  Name : Vivek Vilas Limbore
##  Problem : Write a program which accepts one 
##            number and prints sum of first N
##            natural numbers.
##
######################################################
##
##  Input : 5
##  Output : 15
##
######################################################
def Summation(No):
    Sum = 0

    for i in range(1, No + 1):
        Sum = Sum + i

    
    return Sum


def main():
    Value = int(input("Enter number : "))
    iRet = Summation(Value)
    
    print("Summation is : ", iRet)

if __name__ == "__main__":
    main()