"""
Dice module -- handles random dice generation using the random module.
"""

import random


def roll_dice():
    """Roll a single six-sided die and return the result (1-6)."""
    return random.randint(1, 6)
