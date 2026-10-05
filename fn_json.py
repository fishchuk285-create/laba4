import json

def convert_dict_to_json_str(data: dict) -> str:
    """Перетворює словник у JSON-строку."""
    return json.dumps(data, indent=2, ensure_ascii=False)