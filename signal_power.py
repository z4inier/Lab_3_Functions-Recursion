# media_engine.py

def audit_log(func):
    """Decorator that logs authorization status."""
    def wrapper(*args, **kwargs):
        print("Authorization Started")
        result = func(*args, **kwargs)
        print("Authorization Completed")
        return result
    return wrapper

def signal_shutdown(power):
    """
    Mission: Implement a Recursive Signal Shutdown Simulation.
    Logic: Print current strength, decrement by 1, and return total calls.
    """
    # Base case: power == 0
    if power == 0:
        return 0
    
    # Recursive behavior
    print(f"Current signal strength: {power}")
    
    # Decrement by 1 and track calls
    return 1 + signal_shutdown(power - 1)
