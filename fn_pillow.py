from PIL import Image

def create_blank_image(width: int, height: int, color: str = "blue") -> str:
    """Створює просте однотонне зображення та зберігає його."""
    img = Image.new("RGB", (width, height), color=color)
    img_name = "output_test.png"
    img.save(img_name)
    return f"Зображення збережено як {img_name}"