from src.domain.repository.UserRepository import *


def add_user(user_data: dict):
    try:
        user = User(
            user_data.get('id'),
            user_data.get('email'),
            user_data.get('password')
        )
        return add(user.to_dict())
    except Exception:
        return False


def get_users():
    return get()


def get_bid(user_id: int):
    get_by_id(user_id)


def update_user(user_id: int, user_data: dict):
    update(user_id, User(
        user_data.get('id'),
        user_data.get('email'),
        user_data.get('password')
    ))


def delete_user(user_id: int):
    delete(user_id)
