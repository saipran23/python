
## when to use multithreading?
# 1. I/O Bound task - task that spend more time waiting for I / O oprations (e.g file operation, network requests).
# 2. concurrently operation- when you want to improve the performance of your program by running multiple tasks concurrently.

import threading
import time

def print_numbers():
    for i in range(1, 6):
        print(f"Number: {i}")
        # time.sleep(1)  # Simulate a delay
        
def print_letters():
    for letter in ['A', 'B', 'C', 'D', 'E']:
        print(f"Letter: {letter}")
        # time.sleep(1)  # Simulate a delay

t = time.time()
print_numbers()
print_letters()
print(f"Time taken without multithreading: {time.time()- t} seconds")
