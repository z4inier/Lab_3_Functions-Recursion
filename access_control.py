SEED_NUM = 3
FAVORITE_ARTIST = "TJ"
CONTROL_NUM = max(1, SEED_NUM)  

# access_control.py

def audit_log(func):
    """Decorator that logs the start and completion of authorization."""
    def wrapper(*args, **kwargs):
        print("Authorization Started")
        result = func(*args, **kwargs)
        print("Authorization Completed")
        return result
    return wrapper

def compute_access_level(control):
    """Calculates access level based on CONTROL_NUM and Artist Name length."""
    # Using 'TJ' as the artist based on your input
    FAVORITE_ARTIST = "TJ" 
    return control * 3 + len(FAVORITE_ARTIST)

def validate_access(level, control):
    """Compares access level against a calculated threshold."""
    threshold = control * 5
    if level >= threshold:
        return "ACCESS GRANTED"
    else:
        return "ACCESS DENIED"