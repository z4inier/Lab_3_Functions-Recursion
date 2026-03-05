# media_engine.py

# This is the decorator to log the process
def monitor(func):
    def wrapper(*args, **kwargs):
        print("Processing Started")
        result = func(*args, **kwargs)
        print("Processing Completed")
        return result
    return wrapper

# This is the generator that yields squared even numbers
def play_count_stream(limit):
    for i in range(limit + 1):
        # Check if the number is even
        if i % 2 == 0:
            # Yield the square of the number
            yield i ** 2