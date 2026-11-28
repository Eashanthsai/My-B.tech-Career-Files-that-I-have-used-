import schedule
import time
def task():
    print("Welcome to Python class!")

schedule.every(5).seconds.do(task)
while True:
    schedule.run_pending()
    time.sleep(1)