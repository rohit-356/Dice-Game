"""
Logic module -- contains the core game logic for each round.
Determines the winner by comparing dice rolls.
"""

from game.dice import roll_dice


def play_round(scoreboard):
    """
    Play one round of the dice game.
    Both the player and computer roll a die, the higher roll wins.
    Returns a dict with the round details.
    """
    player_roll = roll_dice()
    computer_roll = roll_dice()

    if player_roll > computer_roll:
        result = "win"
    elif player_roll < computer_roll:
        result = "lose"
    else:
        result = "draw"

    # Record the result in the scoreboard
    scoreboard.record_result(player_roll, computer_roll, result)

    return {
        "player_roll": player_roll,
        "computer_roll": computer_roll,
        "result": result,
    }
