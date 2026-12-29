#######################################################
##
##  Name : Vivek Vilas Limbore
##  Problem : Write a lambda function which accept one
##            number and return true if number is Odd
##            otherwise false.
##
#######################################################
##
##  Input : 78 90 
##  Output : 90
##
#######################################################
CheckOdd = lambda Value : Value % 2 != 0

def main():
    No = int(input("Enter first number : "))
      
    Ans = CheckOdd(No)
    
    if(Ans):
        print("Number is Odd")
    else:
        print("Number is Even")

if __name__ == "__main__":
    main()