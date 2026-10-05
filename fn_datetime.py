from datetime import datetime

def get_current_time_formatted() -> str:
    """Повертає поточну дату та час у форматованому вигляді."""
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")