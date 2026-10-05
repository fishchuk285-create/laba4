from pydantic import BaseModel

class UserProfile(BaseModel):
    id: int
    username: str
    is_active: bool = True

def validate_user_data(user_dict: dict) -> str:
    """Валідує дані користувача через Pydantic схему."""
    user = UserProfile(**user_dict)
    return f"Користувач {user.username} (ID: {user.id}) успішно валідований."