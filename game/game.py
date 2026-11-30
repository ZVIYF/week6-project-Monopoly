from data.board import BOARD
from prints.game import welcome_print, show_player, show_move, show_players, game_over
from .players import get_players, switch_players
from .dice import throw_dices
from .logic import move_position_value, manage_full_round, manage_position, jail_turn
from validations.game import is_bankrupt


def start_game():
    welcome_print()
    board = BOARD
    players = get_players()
    running = True
    while running:
        player = players["current"]
        show_player(player)
        turn(players, board)
        show_players(players)
        if is_bankrupt(player):
            running = False
        switch_players(players)
    game_over(players)


def turn(players: dict, board: list):
    player = players["current"]
    if player["jail"]:
        jail_turn(player)
    else:
        dices = throw_dices()
        move_position_value(player, sum(dices))
        show_move(player, board, dices=dices)
        manage_full_round(player, board)
        manage_position(players, board)
    