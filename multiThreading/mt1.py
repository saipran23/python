
import threading
import time


def print_numbers():
    for i in range(5):
        time.sleep(2)
        print(f"Number: {i}")
    
    
def print_letters():
    for letter in "saireddy":
        time.sleep(2)
        print(f"letter: {letter}")
        


t1 = threading.Thread(target=print_numbers)
t2 = threading.Thread(target=print_letters)

t1.start()
t2.start()

t = time.time()     

t1.join()
t2.join()


print(f"Time taken without multithreading: {time.time() - t} seconds")
