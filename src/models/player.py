class Player:
    """Represents a player in the quiz."""

    def __init__(self, name: str) -> None:
        if not isinstance(name, str):
            raise TypeError("Player name must be a string")
        name = name.strip()
        if not name:
            raise ValueError("Player name cannot be empty.")
        self.name = name
        self.score = 0
        # Changed to list of tuples to allow duplicate questions
        self._answer_history: list[tuple[str, bool]] = []
        # Keep dict for displaying incorrect answers
        self.answers: dict[str, bool] = {}
        # Store question details for showing correct answers at the end
        self.question_details: dict[
            str, tuple
        ] = {}  # question_text -> (correct_answer, explanation)

    def record_answer(
        self, question: str, correct: bool, correct_answer: str = "", explanation: str = ""
    ) -> None:
        """Record an answer and update the score."""
        self._answer_history.append((question, correct))
        self.answers[question] = correct  # Last answer for this question
        # Store question details for later display
        self.question_details[question] = (correct_answer, explanation)
        # Calculate score based on the latest answer for each question
        self.score = sum(1 for is_correct in self.answers.values() if is_correct)

    def __str__(self) -> str:
        """Return string representation of the player."""
        return f"Player: {self.name}, Score: {self.score}"

    def __repr__(self) -> str:
        """Return detailed string representation of the player."""
        return f"Player(name='{self.name}')"

    def __eq__(self, other) -> bool:
        """Compare two players for equality based on their names."""
        if not isinstance(other, Player):
            return NotImplemented
        return self.name == other.name
