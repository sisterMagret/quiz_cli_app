import uuid
from dataclasses import dataclass, field


@dataclass
class Question:
    """Represents a quiz question with unique identifier."""

    text: str
    options: list[str]
    correct_answer: str
    explanation: str = ""
    id: str = field(default_factory=lambda: str(uuid.uuid4()))
    category: str = "General Knowledge"
    difficulty: str = "medium"

    def __post_init__(self):
        """Validate question attributes after initialization."""
        if not isinstance(self.text, str):
            raise TypeError("Question text must be a string")
        if not isinstance(self.options, list):
            raise TypeError("Options must be a list")
        if not all(isinstance(opt, str) for opt in self.options):
            raise TypeError("All options must be strings")
        if not isinstance(self.correct_answer, str):
            raise TypeError("Correct answer must be a string")
        
        # Clean up whitespace
        self.text = self.text.strip()
        self.options = [opt.strip() for opt in self.options]
        self.correct_answer = self.correct_answer.strip()
        self.explanation = self.explanation.strip()
        
        # Validate content
        if not self.text:
            raise ValueError("Question text cannot be empty")
        if len(self.options) < 2:
            raise ValueError("Question must have at least 2 options")
        if len(set(self.options)) != len(self.options):
            raise ValueError("Options must be unique")
        if self.correct_answer not in self.options:
            raise ValueError("Correct answer must be one of the options")

    def is_correct(self, answer: str) -> bool:
        """Check if user's answer matches the correct answer (case-insensitive)."""
        if not isinstance(answer, str):
            raise TypeError("Answer must be a string")
        return answer.strip() == self.correct_answer
    
    def __str__(self) -> str:
        """Return string representation of the question."""
        return f"Question: {self.text}\nOptions: {self.options}"
    
    def __repr__(self) -> str:
        """Return detailed string representation of the question."""
        return f"Question(text='{self.text}', options={self.options}, correct_answer='{self.correct_answer}', explanation='{self.explanation}')"
    
    def __eq__(self, other) -> bool:
        """Compare two questions for equality based on text, options, and correct answer."""
        if not isinstance(other, Question):
            return NotImplemented
        return (self.text == other.text and 
                self.options == other.options and 
                self.correct_answer == other.correct_answer)