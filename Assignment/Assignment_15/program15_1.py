#####################################################################
##
##  Name : Vivek Vilas Limbore
##  Problem : Write lambda function using map() which accepts a list
##            list of numbers and returns a list of square of each
##            number.
##
#####################################################################
##
##  Input : 2 3 4 5
##  Output : 4 9 16 25
##
#####################################################################
Square = lambda List : List**2

def main():
    Data = list()
    
    Size = int(input("Enter size of list : "))
    
    if (Size <= 0):
            print("Size must be positive or greater than zero")
            return
    
    for i in range(Size):
        no = int(input())
        Data.append(no)
        
    MData = list(map(Square, Data, 0))
    
    print("Data after map : ", MData)
        
if __name__ == "__main__":
    main()