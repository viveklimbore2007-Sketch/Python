#####################################################################
##
##  Name : Vivek Vilas Limbore
##  Problem : Write lambda function using filter() which accepts a list
##            list of numbers and returns a list of Even of each
##            number.
##
#####################################################################
##
##  Input : [2, 3, 4, 5]
##  Output : [2,4]
##
#####################################################################
Even = lambda List : List % 2 == 0

def main():
    Data = list()
    
    Size = int(input("Enter size of list : "))
    
    if (Size <= 0):
            print("Size must be positive or greater than zero")
            return
    
    for i in range(Size):
        no = int(input())
        Data.append(no)
        
    FData = list(filter(Even, Data))
    
    print("Data after filter : ", FData)
        
if __name__ == "__main__":
    main()