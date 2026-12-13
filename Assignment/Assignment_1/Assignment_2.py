def Addition(iNo1, iNo2):
    Result = 0
    Result = iNo1 + iNo2
    return Result

def Subtraction(iNo1, iNo2):
    Result = 0
    Result = iNo1 - iNo2
    return Result

def Multiplication(iNo1, iNo2):
    Result = 0
    Result = iNo1 * iNo2
    return Result

def Division(iNo1, iNo2):
    Result = 0
    Result = iNo1 / iNo2
    return Result

def main():
    iValue1 = int(input("Enter first number : "))
    iValue2 = int(input("Enter second number : "))
    
    Ans = 0
    Ans = Addition(iValue1, iValue2)
    print("Addition is : ", Ans)
    
    Ans = Subtraction(iValue1, iValue2)
    print("Subtraction is : ", Ans)

    Ans = Multiplication(iValue1, iValue2)
    print("Multiplication is : ", Ans)
    
    Ans = Division(iValue1, iValue2)
    print("Division is : ", Ans)

if __name__ == "__main__":
    main()