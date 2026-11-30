def has_enough_money(player: dict, amount: int)-> bool:
    return player["balance"] >= amount


def is_bankrupt(player: dict)-> bool:
    return not player["active"]