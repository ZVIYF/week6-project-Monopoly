from random import choice
from data.surprise import SURPRISES


def get_surprise_card()-> dict:
    return choice(SURPRISES)
    