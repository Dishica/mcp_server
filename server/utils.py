import logging
import datetime

# Configure logging once at import
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    handlers=[
        logging.StreamHandler()
    ]
)

def log_info(message: str):
    """Log an informational message."""
    logging.info(message)

def log_error(message: str):
    """Log an error message."""
    logging.error(message)

def timestamp() -> str:
    """Return the current timestamp as a string."""
    return datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

def safe_execute(func, *args, **kwargs):
    """
    Run a function safely, catching exceptions.
    Returns either the function result or an error dict.
    """
    try:
        return func(*args, **kwargs)
    except Exception as e:
        log_error(f"Error in {func.__name__}: {e}")
        return {"error": str(e)}