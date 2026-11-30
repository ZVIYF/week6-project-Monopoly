from random import randint


def throw_dice():
    dice = randint(1, 6)
    return dice


def throw_dices():
    input("Press Enter to roll:")
    dice_1 = throw_dice()
    dice_2 = throw_dice()
    return dice_1, dice_2

