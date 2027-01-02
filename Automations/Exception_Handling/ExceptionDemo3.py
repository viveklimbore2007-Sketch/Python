def main():
    Ans = 0
    try:
        print("Enter first number : ")
        No1 = int(input())
        
        print("Enter second number : ")
        No2 = int(input())
        
        Ans = No1 / No2
    except ZeroDivisionError :
        print("Unable to divide by 0")
        
    except ValueError :
        print("Unable to divide with non integer")
    
    finally:
        print("Code execute successfully")
        
    print("Division is : ", Ans)

if __name__ == "__main__":
    main()