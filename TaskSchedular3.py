import schedule
import time
import datetime

def Display():
    print("Jay Ganesh...")

def main():
    print("inside task schedular:",datetime.datetime.now())

    schedule.every(5).seconds.do(Display)

    # wait
if __name__=="__main__":
    main()