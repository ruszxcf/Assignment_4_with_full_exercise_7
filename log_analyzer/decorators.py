import time

def log_call(func):
    def wrapper(*args, **kwargs):
        current_time = time.strftime("%Y-%m-%d %H:%M:%S")
        print(f"[Log] Function '{func.__name__}' was called at {current_time}")
        return func(*args, **kwargs)

    return wrapper

def timer(func):
    def wrapper(*args, **kwargs):
        start_time = time.time()
        result = func(*args, **kwargs)
        end_time = time.time()
        execution_time = end_time - start_time
        print(f"[Timer] Function '{func.__name__}' took {execution_time:.4f} seconds to run")
        return result

    return wrapper