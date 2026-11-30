from prints.game import print_full_round, show_payment, print_bought_meessege, print_jail_turn, show_surprise_card, show_move
from validations.game import has_enough_money
from inputs.inputs import ask_to_buy
from .surprises import get_surprise_card


def manage_full_round(player:dict, board: list):
    if player["position"] >= len(board):
        full_round_bonus(player)
        move_position_value(player, (-1 * len(board)))
        print_full_round(player)
        

def full_round_bonus(player:dict):
    player["balance"] += 200


def move_position_value(player:dict, move: int):
    player["position"] += move


def manage_position(players, board):
    player = players["current"]
    other = players["next"]
    position = board[player["position"]]
    match position["type"]:
        case "property":
            manage_property(player, position, other)
        case "tax":
            payment(player, position["amount"])
        case "jail":
            player["jail"] = True
        case "surprise":
            surprise_turn(players, board)


def buy_property(player: dict, position: dict):
    payment(player, position["price"], position=position)
    position["owner"] = player["name"]


def payment(player: dict, amount: int, other = None, position = None):
    if has_enough_money(player, amount):
        player["balance"] -= amount
        if other:
            other["balance"] += amount
    else:
        if other:
            amount = player["balance"]
            other["balance"] += amount
        player["balance"] = 0
        disqualify_player(player)
    show_payment(player, amount, other, position)
        

def disqualify_player(player: dict):
    player["active"] = False


def jail_turn(player: dict):
    player["jail"] = False
    print_jail_turn(player)


def surprise_turn(players: dict, board: list):
    player = players["current"]
    card = get_surprise_card()
    show_surprise_card(card)    
    match card["type"]:
        case "action":
            move_position_value(player, card["amount"])
            show_move(player, board, action=True)
            manage_position(players, board)
        case _:
            player["balance"] += card["amount"]


def manage_property(player: dict, position: dict, other: dict):
    if position["owner"] is None:
        if (has_enough_money(player, position["price"])) and (ask_to_buy(position) == "y"):
            buy_property(player, position)
    elif position["owner"] == other["name"]:
        payment(player, position["rent"], other)
