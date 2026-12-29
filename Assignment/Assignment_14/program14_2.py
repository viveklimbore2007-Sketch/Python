######################################################
##
##  Name : Vivek Vilas Limbore
##  Problem : Write a lambda function which accept one
##            number and return Cube of that number.
##
######################################################
##
##  Input : 4
##  Output : 64
##
######################################################
Cube = lambda No: No**3
    

def main():
    No = int(input("Enter number : "))
    
    Ans = Cube(No)
    
    print("Cube is : ", Ans)

if __name__ == "__main__":
    main()