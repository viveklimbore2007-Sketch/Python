######################################################
##
##  Name : Vivek Vilas Limbore
##  Problem : Write a program which accepts one 
##            number and prints multiple table of
##            that number.
##
######################################################
##
##  Input : 4
##  Output : 4 8 16 20 24 28 32 36 40.
##
######################################################
def Multiplication_table(No):
    iMult = 0
    
    for i in range(1,11):
        iMult = i * No
        print(iMult)

def main():
    Value = int(input("Enter number : "))
    Multiplication_table(Value)

if __name__ == "__main__":
    main()
