#####################################################################
##
##  Name : Vivek Vilas Limbore
##  Problem : Write lambda function using reduce() which accepts a list
##            list of numbers and returns Maximum.
##
#####################################################################
##
##  Input : [2, 3, 4, 5]
##  Output : 5
##
#####################################################################
from functools import reduce

Maximum = lambda A,B : A if A > B else B

def main():
    data = list()
    
    size = int(input("Enter size of list : "))
    
    if (size <= 0):
        print("Size must be positive or greater than zero")
        return
    
    for i in range(size):
        no = int(input("."))
        data.append(no)
    
    print(data)
    
    Rdata = reduce(Maximum, data, 0)
    
    print("data after reduce : ", Rdata)
 
        
if __name__ == "__main__":
    main()