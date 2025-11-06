from ..models import Player


class Scoreboard:
    """Handles displaying and computing user statistics."""

    @staticmethod
    def display_summary(players: list[Player]) -> None:
        """Display the results of all players."""
        print("\n=== Quiz Results ===")

        if not players:
            print("No players to display")
            return

        print("\nPlayer Rankings:")
        # Display individual scores in descending order
        sorted_players = sorted(players, key=lambda p: p.score, reverse=True)
        for i, player in enumerate(sorted_players, 1):
            print(f"{i}. {player.name}: {player.score} ({player.score}/{len(player.answers)})")

        # Display statistics
        highest = max(players, key=lambda p: p.score)
        avg_score = sum(p.score for p in players) / len(players)

        print("\nStatistics:")
        print(f"Total Players: {len(players)}")
        print(f"Top Score: {highest.score}")
        print(f"Top Player: {highest.name}")
        print(f"Average Score: {avg_score:.2f}")
        print("\n=== End of Quiz Results ===")
