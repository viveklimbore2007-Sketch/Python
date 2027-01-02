import schedule
import time
import datetime

def Display():
    print("Jay Ganesh...")

def main():
    print("Inside task scheduler : ", datetime.datetime.now())

    schedule.every(5).second.do(Display)
if __name__ == "__main__":
    main