#######################################################
##
##  Name : Vivek Vilas Limbore
##  Problem : Write a lambda function which accept one
##            number and return true if number is even
##            otherwise false.
##
#######################################################
##
##  Input : 78 90 
##  Output : 90
##
#######################################################
CheckEven = lambda Value : Value % 2 == 0

def main():
    No = int(input("Enter first number : "))
      
    Ans = CheckEven(No)
    
    if(Ans):
        print("Number is even")
    else:
        print("Number is odd")

if __name__ == "__main__":
    main()