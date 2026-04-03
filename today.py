from main import check_time


@check_time
def perebor():
    nums = range(1, 10000000)
    for i in nums:
        i = i ** 2
        print(i)

@check_time
def fibonacci(n):
    if n <= 0:
        return 0
    elif n == 1:
        return 1
    else:
        return fibonacci(n-1) + fibonacci(n-2)

fibonacci(100)