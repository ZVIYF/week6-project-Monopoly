def is_valid_name(name: str)-> bool:
    if name:
        return True
    return False


def is_yes_or_no(user_input:str):
    return user_input in ["y", "n"]