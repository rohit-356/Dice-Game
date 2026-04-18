# Dice Roll Game

A menu-driven dice roll game built in Python using package architecture. Player vs Computer -- roll the dice and see who wins!

## Features

- **Roll the Dice** -- Player and Computer each roll a die; the higher roll wins the round.
- **Scoreboard** -- Track wins, losses, and draws across multiple rounds.
- **Round History** -- View a table of all rounds played with results.
- **ASCII Dice Art** -- Visual dice faces displayed after each roll.

## Project Structure

```
dice_game/
├── main.py              # Entry point (menu loop, no game logic)
├── README.md
├── .gitignore
└── game/                # Package containing all logic
    ├── __init__.py      # Public API exports
    ├── dice.py          # Random dice rolling using random module
    ├── logic.py         # Round logic and winner determination
    ├── scoreboard.py    # Score and history tracking
    └── display.py       # Menu, dice art, and result rendering
```

## How to Run

```bash
python main.py
```

## Architecture

- **main.py** -- Contains only the menu loop and delegates all operations to the `game` package.
- **game/dice.py** -- Uses `random.randint()` to simulate a fair six-sided die.
- **game/logic.py** -- Plays a round by rolling for both sides and comparing results.
- **game/scoreboard.py** -- `Scoreboard` class that tracks wins, losses, draws, and round history.
- **game/display.py** -- Renders the menu, ASCII dice faces, scoreboard, and round history.
