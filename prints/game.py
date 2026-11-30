def welcome_print():
    print("=== Monopoly ===")


def show_player(player: dict):
    print(f"{player["name"]}'s turn | Balance: {player["balance"]} NIS")


def print_bought_meessege(player: dict, position: dict):
    print(f"{player["name"]} bought {position["name"]}.")
    

def show_players(players: dict):
    print(f"Balances: {players["current"]["name"]} {players["current"]["balance"]} NIS | {players["next"]["name"]} {players["next"]["balance"]} NIS\n")


def show_payment(player:dict, amount:int, other = None, position = None):
    if position:
        print_bought_meessege(player, position)
    elif other is None:
        print(f"{player["name"]} paid {amount} NIS Taxes.")        
    else:        
        print(f"{player["name"]} paid {other["name"]} {amount} NIS in rent.")        


def print_full_round(player):
    print(f"{player["name"]} complete a full round around the board!")
    print("200 NIS bonus added.")


def show_move(player: dict, board: list, dices = None, action = False):
    if action:
        print(f"Landed on: {board[player["position"] % len(board)]["name"]}")
    else:
        print(f"Dice: {dices[0]} + {dices[1]} = {dices[0] + dices[1]} |  Landed on: {board[player["position"] % len(board)]["name"]}")


def game_over(players: dict):
    print("\n=== Game Over ===")
    show_players(players)
    print(players["current"]["name"], "wins!")


def print_jail_turn(player):
    print(f"{player["name"]} is in jail...")


def show_surprise_card(card: dict):
    print(f"{card["name"]}: {card["messege"]}")