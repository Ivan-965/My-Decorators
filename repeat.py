import functools
"""Модуль с декоратором который позволяет выполнить функцию n раз"""

def repeat_decorator(times = 2):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            result = None
            for i in range(times):
                result = func(*args, **kwargs)

            return result
        return wrapper
    return decorator