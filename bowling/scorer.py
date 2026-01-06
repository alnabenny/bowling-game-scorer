"""
scorer.py

A small Python module to calculate the total score
of a ten-pin bowling game.
"""


def calculate_score(game: str) -> int:
    """
    Calculate total score for a ten-pin bowling game.

    Args:
        game (str): Bowling game notation (e.g. 'X5/9-...')
    Returns:
        int: Total score
    """
    rolls = _parse_rolls(game)
    total_score = 0
    roll_index = 0

    for frame in range(10):
        if rolls[roll_index] == 10:  # Strike
            total_score += 10 + rolls[roll_index + 1] + rolls[roll_index + 2]
            roll_index += 1
        elif rolls[roll_index] + rolls[roll_index + 1] == 10:  # Spare
            total_score += 10 + rolls[roll_index + 2]
            roll_index += 2
        else:  # Open frame
            total_score += rolls[roll_index] + rolls[roll_index + 1]
            roll_index += 2

    return total_score


def _parse_rolls(game: str):
    """Convert game string into a list of numeric roll values."""
    rolls = []

    for ch in game:
        if ch == 'X':
            rolls.append(10)
        elif ch == '-':
            rolls.append(0)
        elif ch == '/':
            rolls.append(10 - rolls[-1])
        else:
            rolls.append(int(ch))

    return rolls
