########################################################################
##
##  Name : Vivek Vilas Limbore
##  Problem : Write lambda function using filter() which accepts a list
##            of numbers and returns the count of even numbers. 
##
########################################################################
##
##  Input : [2,3,4,5,6,7,8]
##  Output : 4
##
########################################################################
CountEven =  lambda No: No % 2 == 0

def main():
    Data = list()
    
    Size = int(input("Enter size of list : "))
    
    if (Size <= 0):
            print("Size must be positive")
            return
    
    for i in range(Size):
        no = int(input())
        Data.append(no)
      
    Result = list(filter(CountEven, Data))
        
    print("Count of even numbers are : ", len(Result))
            
if __name__ == "__main__":
    main()