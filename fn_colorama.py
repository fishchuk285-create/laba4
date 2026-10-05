from colorama import Fore, Style, init

init(autoreset=True)

def print_colored_message(text: str) -> str:
    """Повертає кольоровий текст для терміналу."""
    return f"{Fore.GREEN}{Style.BRIGHT}{text}{Style.RESET_ALL}"