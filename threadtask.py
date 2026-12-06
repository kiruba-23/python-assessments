import time
import threading

def studying():
    subject=input("Enter subject: ")
    studyhours=int(input("Enter your studying hours: "))
    print(f"I am studying {subject} subject for {studyhours}")
    time.sleep(1)

def exercising():
    count=int(input("Enter your exercise count:"))
    exercisename=input("Enter your exercise name: ")
    print(f"i am doing {exercisename} in {count} times")
    time.sleep(1)

def palying():
    game=input("Enter your playing name: ")
    hours=int(input("Enter hours for playing: "))
    print(f"i am palying {game} for {hours} hours: ")
    time.sleep(1)

t1=threading.Thread(target=studying)
t2=threading.Thread(target=exercising)
t3=threading.Thread(target=palying)

t1.start()
t2.start()
t3.start()

t1.join()
t2.join()
t3.join()
print("Thread completed")
#

from concurrent.futures import ThreadPoolExecutor
import time

def downloading():
    print("downloading")
    time.sleep(2)
    print("The file downloading completed succesfully")

with ThreadPoolExecutor(max_workers=3) as executor:

 while True:
    filename=input("Enter your file name: ")
    if filename =="python":
        break
    executor.submit(downloading,filename)
