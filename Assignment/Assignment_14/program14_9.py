#############################################################
##
##  Name : Vivek Vilas Limbore
##  Problem : Write a lambda function which accept one
##            number and return true if number is divisible
##            otherwise false.
##
#############################################################
##
##  Input : 15 / 5 
##  Output : 3
##
#############################################################
Divisible = lambda Value : Value % 5 == 0

def main():
    No = int(input("Enter first number : "))
    
    if(No == 0):
        print("Invalid input")
        return
      
    Ans = Divisible(No)
        
    print(Ans)

if __name__ == "__main__":
    main()