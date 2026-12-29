# python Demo.py --h
# python Demo.py --u
import sys
def main():
    if(len(sys.argv)==1):
        print("unable to proceed")
        print("Use --h for getting help")
        print("Use --u for getting help")
        return

    if(len(sys.argv)==2):
        if(sys.argv[1] =="--h" or "--H"):
            print("for division enter 2 number seprated by space")
            print(f"Example : python {sys.argv[0]} 21 7")
            return
        
        elif(sys.argv[1]=="--u" or sys.argv[1] == "--U"):
            print(f"Example : python {sys.argv[0]} 21 7")
            print("Fiesr argument : any interger")
            print("Second argument : any interger")
            return
        else:
            print("Invalid flag : use Either --h or --u")


            return

    if(len(sys.argv) != 3):   #Filter
        print("Invalid no of Arguments")
        return

    print("-"*41)
    print("---- Marvellous Automations Sysytem ----")
    print("-"*41)
    
    No1 = int(sys.argv[1])
    No2 = int(sys.argv[2])

    Ans = No1/No2

    print("Division is :",Ans)

    print("-"*41)
    print("--------------- Thank you ---------------")
    print("-"*41)

if __name__=="__main__":
    main()