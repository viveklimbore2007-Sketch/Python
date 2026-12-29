###########################################################
##
##  Name : Vivek Vilas Limbore
##  Problem : Write a lambda function which accept two
##            number and return Addition of numbers
##
###########################################################
##
##  Input : 2 + 3
##  Output : 5
##
###########################################################
Addition = lambda No1, No2: No1+No2
    

def main():
    No1 = int(input("Enter first number : "))
    No2 = int(input("Enter second number : "))
    
    Ans = Addition(No1, No2)

    if(Ans == 0):
        print("Invalid input is given")
        return
    
    print("Addition is : ", Ans)

if __name__ == "__main__":
    main()      