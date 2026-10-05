import os

def get_current_directory_files() -> list:
    """Повертає список файлів у поточній директорії."""
    return os.listdir('.')