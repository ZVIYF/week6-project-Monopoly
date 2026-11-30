from validations.inputs import is_valid_name, is_yes_or_no


def get_player_name(messege: str):
    valid_name = False
    while not valid_name:
        name = input(messege).strip()
        if is_valid_name(name):
            valid_name = True
        else:
            print("Name can't be Empty!")
    return name.title()


def ask_to_buy(position: dict):
    valid_input = False
    while not valid_input:
        user_choice = input(f"Buy {position["name"]} for {position["price"]} NIS? [y/n]: ").strip().lower()
        if is_yes_or_no(user_choice):
            valid_input = True
    return user_choice
