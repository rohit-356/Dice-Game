"""
Dice Roll Game -- Main Entry Point
No game logic here; everything is delegated to the game package.
"""

from game import Scoreboard, show_menu, get_choice
from game import play_round, show_round_result, show_scoreboard
from game.display import show_history


def main():
    print("\n  Welcome to the Dice Roll Game!")
    name = input("  Enter your name: ").strip()

    if not name:
        name = "Player"

    scoreboard = Scoreboard(player_name=name)
    print(f"\n  Hello {name}! Let's roll some dice.\n")

    # ---- Infinite loop menu system ----
    while True:
        show_menu()
        choice = get_choice()

        if choice == "1":
            round_data = play_round(scoreboard)
            show_round_result(round_data, name)
        elif choice == "2":
            show_scoreboard(scoreboard)
        elif choice == "3":
            show_history(scoreboard)
        elif choice == "4":
            print(f"\n  Thanks for playing, {name}! Goodbye!\n")
            break
        else:
            print("  [ERROR] Invalid choice. Please select 1-4.")


if __name__ == "__main__":
    main()
