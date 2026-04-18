"""
Scoreboard module -- tracks wins, losses, and draws across rounds.
"""


class Scoreboard:
    """Keeps a running tally of game results."""

    def __init__(self, player_name):
        self.player_name = player_name
        self.player_wins = 0
        self.computer_wins = 0
        self.draws = 0
        self.rounds_played = 0
        self.history = []

    def record_result(self, player_roll, computer_roll, result):
        """Record the outcome of a single round."""
        self.rounds_played += 1
        self.history.append({
            "round": self.rounds_played,
            "player_roll": player_roll,
            "computer_roll": computer_roll,
            "result": result,
        })

        if result == "win":
            self.player_wins += 1
        elif result == "lose":
            self.computer_wins += 1
        else:
            self.draws += 1

    def get_summary(self):
        """Return a dictionary with the current score summary."""
        return {
            "player_name": self.player_name,
            "rounds_played": self.rounds_played,
            "player_wins": self.player_wins,
            "computer_wins": self.computer_wins,
            "draws": self.draws,
        }

    def get_history(self):
        """Return the full round-by-round history."""
        return self.history
