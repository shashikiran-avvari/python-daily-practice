import time

def stopwatch():
    input("press enter to start timer")
    start_time=time.perf_counter()
    input("press enter to stop timer")
    end_time=time.perf_counter()
    elapsed_time=end_time-start_time
    print("Time",round(elapsed_time,2),"seconds")
    

stopwatch()