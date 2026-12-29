# python Demo.py --h
# python Demo.py --u
import sys
def main():
    if(len(sys.argv)==1):
        print("unable to proceed")
        print("Use --h for getting help")
        print("Use --u for getting help")
        return

    if(len(sys.argv) != 3):   #Filter
        print("Invalid no of Arguments")
        return
    
    No1 = int(sys.argv[1])
    No2 = int(sys.argv[2])

    Ans = No1/No2

    print("Division is :",Ans)

if __name__=="__main__":
    main()