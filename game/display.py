"""
Display module -- handles menu rendering, result display, and user input.
"""


# ---- Dice face art for a nicer output ----
DICE_FACES = {
    1: [
        "+-------+",
        "|       |",
        "|   o   |",
        "|       |",
        "+-------+",
    ],
    2: [
        "+-------+",
        "| o     |",
        "|       |",
        "|     o |",
        "+-------+",
    ],
    3: [
        "+-------+",
        "| o     |",
        "|   o   |",
        "|     o |",
        "+-------+",
    ],
    4: [
        "+-------+",
        "| o   o |",
        "|       |",
        "| o   o |",
        "+-------+",
    ],
    5: [
        "+-------+",
        "| o   o |",
        "|   o   |",
        "| o   o |",
        "+-------+",
    ],
    6: [
        "+-------+",
        "| o   o |",
        "| o   o |",
        "| o   o |",
        "+-------+",
    ],
}


def show_menu():
    """Print the game main menu."""
    print("\n" + "=" * 38)
    print("        DICE ROLL GAME")
    print("=" * 38)
    print("  1. Roll the Dice")
    print("  2. View Scoreboard")
    print("  3. View Round History")
    print("  4. Exit")
    print("=" * 38)


def get_choice():
    """Get the user's menu choice."""
    choice = input("  Enter your choice (1-4): ").strip()
    return choice


def _print_dice_side_by_side(player_roll, computer_roll, player_name):
    """Print two dice faces side by side with labels."""
    player_face = DICE_FACES[player_roll]
    computer_face = DICE_FACES[computer_roll]

    print(f"\n  {player_name:<16} Computer")
    for p_line, c_line in zip(player_face, computer_face):
        print(f"  {p_line}     {c_line}")


def show_round_result(round_data, player_name):
    """Display the result of a single round with dice art."""
    _print_dice_side_by_side(
        round_data["player_roll"],
        round_data["computer_roll"],
        player_name,
    )

    print()
    print(f"  {player_name} rolled: {round_data['player_roll']}")
    print(f"  Computer rolled: {round_data['computer_roll']}")
    print()

    if round_data["result"] == "win":
        print(f"  >> {player_name} wins this round!")
    elif round_data["result"] == "lose":
        print("  >> Computer wins this round!")
    else:
        print("  >> It's a draw!")


def show_scoreboard(scoreboard):
    """Display the current score summary."""
    summary = scoreboard.get_summary()

    print("\n" + "=" * 38)
    print("          SCOREBOARD")
    print("=" * 38)
    print(f"  Player        : {summary['player_name']}")
    print(f"  Rounds Played : {summary['rounds_played']}")
    print(f"  Wins          : {summary['player_wins']}")
    print(f"  Losses        : {summary['computer_wins']}")
    print(f"  Draws         : {summary['draws']}")
    print("=" * 38)

    if summary["rounds_played"] > 0:
        if summary["player_wins"] > summary["computer_wins"]:
            print(f"  Overall Leader: {summary['player_name']}")
        elif summary["computer_wins"] > summary["player_wins"]:
            print("  Overall Leader: Computer")
        else:
            print("  Overall: It's tied!")
    print()


def show_history(scoreboard):
    """Display the full round-by-round history."""
    history = scoreboard.get_history()

    print("\n" + "=" * 50)
    print("            ROUND HISTORY")
    print("=" * 50)

    if not history:
        print("  No rounds played yet.")
    else:
        print(f"  {'Round':<8} {'Player':<10} {'Computer':<10} {'Result':<10}")
        print("  " + "-" * 46)
        for entry in history:
            result_text = entry["result"].upper()
            print(
                f"  {entry['round']:<8} "
                f"{entry['player_roll']:<10} "
                f"{entry['computer_roll']:<10} "
                f"{result_text:<10}"
            )

    print("=" * 50)
