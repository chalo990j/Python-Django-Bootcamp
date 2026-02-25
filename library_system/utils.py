"""Utility functions, decorators, and closures for the library system."""

import datetime
from functools import wraps


def track_access(func):
    """Decorator that logs method name, arguments, and a timestamp."""
    @wraps(func)
    def wrapper(*args, **kwargs):
        timestamp = datetime.datetime.now().isoformat()
        # Logging precise timestamp, method name, and arguments
        print(
            f"[{timestamp}] LOG: Executing '{func.__name__}' | "
            f"Args: {args[1:]} | Kwargs: {kwargs}"
        )
        return func(*args, **kwargs)
    return wrapper


def permission_check(required_role):
    """Closure returning a decorator for role-based access control."""
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            # Extract role from kwargs, default to 'Guest'
            user_role = kwargs.get('role', 'Guest')
            if user_role != required_role:
                print(
                    f"ACCESS DENIED: '{required_role}' role required. "
                    f"Current role: '{user_role}'."
                )
                return None
            return func(*args, **kwargs)
        return wrapper
    return decorator
