"""def sum_numbers(*args):
    return sum(args)

print(sum_numbers(1,2))

def hello_world():
    print("Hello World")
hello_world()"""

import time

def check_time(func):
    def wrapper(*args,**kwargs):
        start = time.time()
        result = func(*args,**kwargs)
        end = time.time()
        print(f"функция {func.__name__} работала: {end-start:.10f} секунд.")
        return result
    return wrapper

@check_time
def hello_world():
    print("Hello World")
    # time.sleep(5)
    print("Hello World1")


hello_world()