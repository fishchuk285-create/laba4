import numpy as np

def calculate_array_mean(numbers: list) -> float:
    """Обчислює середнє значення масиву за допомогою NumPy."""
    arr = np.array(numbers)
    return float(np.mean(arr))