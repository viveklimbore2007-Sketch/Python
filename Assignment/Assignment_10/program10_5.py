######################################################
##
##  Name : Vivek Vilas Limbore
##  Problem : Write a program which accepts one 
##            number and prints all Odd numbers
##            till that number.
##
######################################################
##
##  Input : 10
##  Output : 2 4 6 8 10
##
######################################################
def Odd(No):
    Sum = 0

    for i in range(1, No + 1):
        if((i % 2) != 0):
            print(i)

def main():
    Value = int(input("Enter number : "))
    Odd(Value)
    
    print("Odd is : ")

if __name__ == "__main__":
    main()