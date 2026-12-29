######################################################
##
##  Name : Vivek Vilas Limbore
##  Problem : Write a lambda function which accept two
##            number and return Maximum number.
##
######################################################
##
##  Input : 78 90 
##  Output : 90
##
######################################################
Maximum = lambda Value1, Value2 : Value1 if Value1 > Value2 else Value2
    

def main():
    No1 = int(input("Enter first number : "))
    No2 = int(input("Enter second number : "))
    
    Ans = Maximum(No1, No2)
    
    if(Ans == 0):
        print("Invalid input")
    else:
        print("Maximum number is : ", Ans)

if __name__ == "__main__":
    main()