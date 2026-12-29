######################################################
##
##  Name : Vivek Vilas Limbore
##  Problem : Write a lambda function which accept two
##            number and returns largest number.
##
######################################################
##
##  Input : 78 90 98
##  Output : 98
##
######################################################
Largest = lambda Value1, Value2, Value3 : Value1 if Value1 > Value2 and Value1 > Value3 else Value2 if Value2 > Value3 else Value3
    
def main():
    No1 = int(input("Enter first number : "))
    No2 = int(input("Enter second number : "))
    No3 = int(input("Enter third number : "))
    
    Ans = Largest(No1, No2, No3)

    print("Largest number is : ", Ans)

if __name__ == "__main__":
    main()