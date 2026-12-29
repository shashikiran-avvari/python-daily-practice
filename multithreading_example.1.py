import threading
import time

print("Thread starts from here.....")

def task(name):
    for i in range(3):
        print(f"{name}:{i}")
        time.sleep(2)
        
if __name__=="__main__":
     
    t1=threading.Thread(target=task,args=('thread-1',))
    t2=threading.Thread(target=task,args=('thread-2',))

    t1.start()
    t2.start()

    t1.join()
    t2.join()

    print("Finished")

        