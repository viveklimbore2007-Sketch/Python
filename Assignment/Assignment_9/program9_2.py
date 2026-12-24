################################################################
##
##  Name : Vivek Vilas Limbore 
##  Problem : Write a program which contains one function named
##            as CkkGreater() that accepts two number and print
##            Greater.
##
################################################################
##
##  Input : 10, 30
##  Output : 30
##
################################################################
def CkkGreater(No1, No2):
    if ((No1 > No2)):
        print(No1)
    else:
        print(No2)

def main():
    iRet = 0
    No1 = int(input("Enter number : "))
    No2 = int(input("Enter number : "))
    
    iRet = CkkGreater(No1, No2)


if __name__ == "__main__":
    main()