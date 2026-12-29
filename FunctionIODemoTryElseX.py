def main():
    Ans = 0
    try:

        print("Enter First number")
        No1 = int(input())

        print("Enter Second number")
        No2 = int(input())
        
        Ans = No1/No2
    except ZeroDivisionError :

        print("unable to divide by Zero")
    except ValueError:
        print("unable to divide by non interger")

    else:
        
        print("Division is :",Ans)

    finally:
        print("Inside Finally Block")

if __name__=="__main__":
    main()