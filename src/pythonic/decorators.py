import time
from functools import wraps

def retry_with_backoff(retries=3, delay=1):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            current_delay = delay
            for i in range(retries):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    print(f"Intento {i+1} fallido. Reintentando en {current_delay}s...")
                    time.sleep(current_delay)
                    current_delay *= 2 
            return func(*args, **kwargs)
        return wrapper
    return decorator