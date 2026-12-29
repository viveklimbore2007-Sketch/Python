###########################################################
##
##  Name : Vivek Vilas Limbore
##  Problem : Write a lambda function which accept two
##            number and return multiplication of numbers
##
###########################################################
##
##  Input : 2 * 3
##  Output : 6
##
###########################################################
Multiplication = lambda No1, No2: No1*No2
    

def main():
    No1 = int(input("Enter first number : "))
    No2 = int(input("Enter second number : "))
    
    Ans = Multiplication(No1, No2)

    if(Ans == 0):
        print("Invalid input is given")
    else:
        print("Multiplication is : ", Ans)

if __name__ == "__main__":
    main()      