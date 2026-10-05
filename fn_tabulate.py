from tabulate import tabulate

def format_data_table(headers: list, data: list) -> str:
    """Форматує список даних у красиву таблицю."""
    return tabulate(data, headers=headers, tablefmt="grid")