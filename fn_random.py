import random

def generate_random_passcode(length: int = 6) -> str:
    """Генерує випадковий цифровий код заданої довжини."""
    return "".join(str(random.randint(0, 9)) for _ in range(length))