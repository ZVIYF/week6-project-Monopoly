from inputs.inputs import get_player_name


def get_player(player_number: int)-> dict:
    player = {
        "name": get_player_name(f"Enter Player {player_number} name: "),
        "balance": 1500,
        "position": 0,
        "jail": False,
        "active": True
    }
    return player


def get_players()-> dict:
    players = {
        "current": get_player(1),
        "next": get_player(2)
    }
    return players


def switch_players(players: dict):
    players["current"], players["next"] = players["next"], players["current"]