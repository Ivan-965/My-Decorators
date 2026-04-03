from repeat import repeat_decorator



@repeat_decorator(times=5)
def perebor():
    nums = range(1, 3)
    for i in nums:
        i = i ** 2
        print(i)

@repeat_decorator(times=1)
def fibonacci(n):
    print("Fibonacci numbers:")
    if n <= 0:
        return 0
    elif n == 1:
        return 1
    else:
        return fibonacci(n-1) + fibonacci(n-2)

@repeat_decorator(times=3)
def hello_world():
    print("Hello World")
    # time.sleep(5)
    print("Hello World1")

hello_world()
perebor()
# res = fibonacci(2)
# print(res)