import json
import random
import uuid

from ..models import Player, Question
from ..utils.exceptions import InvalidInputError


class QuizEngine:
    """Core quiz logic for multi-user quiz system."""

    def __init__(self, questions: list[Question]) -> None:
        """Initialize quiz engine with a list of questions."""
        if not questions:
            raise ValueError("Questions list cannot be empty")
        if not all(isinstance(q, Question) for q in questions):
            raise TypeError("All items must be Question instances")
        self.questions = questions

    def select_question_count(self) -> int:
        """Prompt user to choose how many questions to answer."""
        while True:
            try:
                total = int(
                    input(f"\nEnter number of questions (10–{len(self.questions)}): ").strip()
                )
                if 10 <= total <= len(self.questions):
                    return total
                print(f"Please enter a number between 10 and {len(self.questions)}.")
            except ValueError:
                print("Invalid input. Enter a valid number.")

    def run_quiz_for_player(self, player: Player) -> None:
        """Run quiz for a single player session."""
        print(f"\nWelcome, {player.name}! Let's start your quiz.")

        num_questions = self.select_question_count()
        selected_questions = random.sample(self.questions, num_questions)
        random.shuffle(selected_questions)

        for idx, question in enumerate(selected_questions, 1):
            print(self._get_question_display(question, idx))

            try:
                answer = self._get_player_answer(question)
                correct = question.is_correct(answer)
                player.record_answer(
                    question.text, correct, question.correct_answer, question.explanation
                )
                self._display_answer_feedback(question, correct)
            except InvalidInputError as e:
                print(f"Error: {e}")
                continue

        print(f"\n{player.name}, your total score: {player.score}/{num_questions}")
        self.display_incorrect_answers(player)

    def display_incorrect_answers(self, player: Player) -> None:
        """Show which questions the player missed with correct answers."""
        incorrect = {q: ok for q, ok in player.answers.items() if not ok}
        if incorrect:
            print("\nIncorrect answers:")
            for question_text in incorrect.keys():
                correct_answer, explanation = player.question_details.get(
                    question_text, ("Unknown", "")
                )
                print(f" - {question_text}")
                print(f"   Correct answer: {correct_answer}")
                if explanation:
                    print(f"   Explanation: {explanation}")
                print()  # Empty line for better readability
        else:
            print("\nPerfect score! 🎉")

    def _get_question_display(self, question: Question, idx: int = None) -> str:
        """Format a question for display."""
        idx_text = f"\nQuestion {idx}: " if idx is not None else "\n"
        display = f"{idx_text}{question.text}\n"
        for i, option in enumerate(question.options, 1):
            display += f"{i}. {option}\n"
        return display.rstrip()

    def _get_player_answer(self, question: Question) -> str:
        """Get and validate player's answer choice, returns the selected option."""
        while True:
            try:
                choice = input("Your answer (1-4): ").strip()
                if not choice.isdigit() or not (1 <= int(choice) <= len(question.options)):
                    raise InvalidInputError("Invalid choice number.")
                answer_index = int(choice) - 1
                return question.options[answer_index]
            except InvalidInputError:
                print(f"Please enter a number between 1 and {len(question.options)}.")

    def _display_answer_feedback(self, question: Question, is_correct: bool) -> None:
        """Display feedback for the player's answer."""
        if is_correct:
            print("✅ Correct!")
        else:
            print("❌ Incorrect! The correct answer was:", question.correct_answer)
        if question.explanation:
            print("Explanation:", question.explanation)

    @staticmethod
    def load_questions(file_path: str) -> list[Question]:
        """Load quiz questions from a JSON file."""
        with open(file_path, encoding="utf-8") as f:
            data = json.load(f)

        questions = []
        for q in data:
            if "id" not in q:
                q["id"] = str(uuid.uuid4())
            questions.append(Question(**q))
        return questions
