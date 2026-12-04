
import multiprocessing
import math
import time
import sys



sys.set_int_max_str_digits(100000000) # Increase the maximum number of digits for integer conversion

def compute_factorial(n):
    print(f"Computing factorial of {n}")
    res = math.factorial(n)
    print(f"Factorial of {n} is {res}")
    return res


if __name__ == "__main__":
    numbers = [100000, 200000, 300000, 400000]
    start_time = time.time()
    
    with multiprocessing.Pool() as pool:
        results = pool.map(compute_factorial, numbers)
    
    end_time = time.time()
    print(f"Results: {results}")
    print(f"Time taken: {end_time - start_time} seconds")