#####################################################################
##
##  Name : Vivek Vilas Limbore
##  Problem : Write lambda function using reduce() which accepts a list
##            list of numbers and returns a list of addition of each
##            number.
##
#####################################################################
##
##  Input : [2, 3, 4, 5]
##  Output : 14
##
#####################################################################
from functools import reduce

addition = lambda A,B : A + B

def main():
    data = list()
    
    size = int(input("Enter size of list : "))
    
    if (size <= 0):
        print("size must be positive or greater than zero")
        return
    
    for i in range(size):
        no = int(input("."))
        data.append(no)
    
    print(data)
    
    Rdata = reduce(addition, data, 0)
    
    print("data after reduce : ", Rdata)
 
        
if __name__ == "__main__":
    main()