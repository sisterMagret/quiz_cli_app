class QuizError(Exception):
    """Base class for quiz-related errors."""


class InvalidInputError(QuizError):
    """Raised when the user provides invalid input."""
