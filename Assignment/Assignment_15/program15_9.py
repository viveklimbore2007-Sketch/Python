########################################################################
##
##  Name : Vivek Vilas Limbore
##  Problem : Write lambda function using reduce() which accepts a list
##            of numbers and returns the product of numbers. 
##
########################################################################
##
##  Input : [2,3,4,5]
##  Output : 120
##
########################################################################
from functools import reduce

Product =  lambda No1, No2 : No1 * No2 

def main():
    Data = list()
    
    Size = int(input("Enter size of list : "))
    
    if (Size <= 0):
            print("Size must be positive")
            return
    
    for i in range(Size):
        no = int(input())
        Data.append(no)
        
    RData = reduce(Product, Data)
    print("Product is : ", RData)
            
if __name__ == "__main__":
    main()