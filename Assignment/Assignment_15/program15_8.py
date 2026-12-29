########################################################################
##
##  Name : Vivek Vilas Limbore
##  Problem : Write lambda function using filter() which accepts a list
##            list of string and returns a list string which is greater 
##            than 5.
##
########################################################################
##
##  Input : [Hello, Bye, Doom, Programmer]
##  Output : [Programmer]
##
########################################################################
Greater = lambda List : len(List) > 5

def main():
    Data = list()
    
    Size = int(input("Enter size of list : "))
    
    if (Size <= 0):
            print("Size must be positive or greater than zero")
            return
    
    for i in range(Size):
        no = str(input())           ##type-casted
        Data.append(no)
        
    FData = list(filter(Greater, Data))
    
    print("String is greater that 5 : ", FData)
        
if __name__ == "__main__":
    main()