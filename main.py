from src.models import Player
from src.services.quiz_engine import QuizEngine
from src.services.scoreboard import Scoreboard


def main() -> None:
    """Main entry point for the quiz game."""
    try:
        quiz = QuizEngine.load_questions("src/data/questions.json")
        engine = QuizEngine(quiz)
        players: list[Player] = []

        while True:
            name = input("\nEnter your name (or 'exit', 'q' to quit): ").strip()
            if name.lower() in ["exit", "q"]:
                break

            player = Player(name)
            engine.run_quiz_for_player(player)
            players.append(player)

            cont = input("\nIs there another player? (y/n): ").strip().lower()
            if cont != "y":
                break

        Scoreboard.display_summary(players)

    except FileNotFoundError:
        print("Error: questions.json not found.")
    except Exception as e:
        print(f"Unexpected error: {e}")


if __name__ == "__main__":
    main()
