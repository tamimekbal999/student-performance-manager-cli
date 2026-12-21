from functools import wraps


def log_operation(func):

    @wraps(func)
    def wrapper(*args, **kwargs):
        print(f"[START] {func.__name__}")

        result = func(*args, **kwargs)

        print(f"[END] {func.__name__}")

        return result
    return wrapper

if __name__ == "__main__":
    @log_operation
    def say_hello():
        print("Hello!")
    say_hello()