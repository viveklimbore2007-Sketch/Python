######################################################
##
##  Name : Vivek Vilas Limbore
##  Problem : Write a lambda function which accept two
##            number and return Minimum number.
##
######################################################
##
##  Input : 78 90 
##  Output : 78
##
######################################################
Minimum = lambda Value1, Value2 : Value1 if Value1 < Value2 else Value2
    
def main():
    No1 = int(input("Enter first number : "))
    No2 = int(input("Enter second number : "))
    
    Ans = Minimum(No1, No2)

    print("Minimum number is : ", Ans)

if __name__ == "__main__":
    main()