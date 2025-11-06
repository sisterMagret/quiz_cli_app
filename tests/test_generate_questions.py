import pytest
from src.utils.generate_questions import (
    CategoryEnum,
    EASY_QUESTIONS,
    MEDIUM_QUESTIONS,
    HARD_QUESTIONS,
)


def test_category_enum():
    """Test that CategoryEnum contains expected categories."""
    assert CategoryEnum.SCIENCE.value == "Science"
    assert CategoryEnum.HISTORY.value == "History"
    assert CategoryEnum.GEOGRAPHY.value == "Geography"
    assert CategoryEnum.TECHNOLOGY.value == "Technology"
    assert CategoryEnum.POP_CULTURE.value == "Pop Culture"
    assert CategoryEnum.LITERATURE.value == "Literature"
    assert CategoryEnum.LOGIC_REASONING.value == "Logic & Reasoning"
    assert CategoryEnum.WORLD_AFFAIRS.value == "World Affairs"
    assert CategoryEnum.SPORTS.value == "Sports"
    assert CategoryEnum.NATURE.value == "Nature"


def test_question_structure():
    """Test that all questions follow the required structure."""
    all_questions = EASY_QUESTIONS + MEDIUM_QUESTIONS + HARD_QUESTIONS

    for question in all_questions:
        # Each question should be a tuple of 4 elements
        assert isinstance(question, tuple)
        assert len(question) == 4

        question_text, options, correct_answer, explanation = question

        # Question text should be a non-empty string
        assert isinstance(question_text, str)
        assert len(question_text) > 0

        # Options should be a list of 4 strings
        assert isinstance(options, list)
        assert len(options) == 4
        assert all(isinstance(opt, str) for opt in options)

        # Correct answer should be in the options
        assert isinstance(correct_answer, str)
        assert correct_answer in options

        # Explanation should be a non-empty string
        assert isinstance(explanation, str)
        assert len(explanation) > 0


def test_question_counts():
    """Test that each difficulty level has an adequate number of questions."""
    assert len(EASY_QUESTIONS) >= 10, "Should have at least 10 easy questions"
    assert len(MEDIUM_QUESTIONS) >= 10, "Should have at least 10 medium questions"
    assert len(HARD_QUESTIONS) >= 10, "Should have at least 10 hard questions"


def test_unique_questions():
    """Test that questions are unique within their difficulty levels."""

    def get_question_texts(questions):
        return [q[0] for q in questions]

    easy_texts = get_question_texts(EASY_QUESTIONS)
    medium_texts = get_question_texts(MEDIUM_QUESTIONS)
    hard_texts = get_question_texts(HARD_QUESTIONS)

    # Check for duplicates within each difficulty
    assert len(easy_texts) == len(set(easy_texts)), "Duplicate easy questions found"
    assert len(medium_texts) == len(set(medium_texts)), "Duplicate medium questions found"
    assert len(hard_texts) == len(set(hard_texts)), "Duplicate hard questions found"


def test_question_options_uniqueness():
    """Test that options for each question are unique."""
    all_questions = EASY_QUESTIONS + MEDIUM_QUESTIONS + HARD_QUESTIONS

    for question in all_questions:
        options = question[1]
        # Check that there are no duplicate options
        assert len(options) == len(set(options)), (
            f"Duplicate options found in question: {question[0]}"
        )


def test_correct_answer_validity():
    """Test that correct answers are valid and present in options."""
    all_questions = EASY_QUESTIONS + MEDIUM_QUESTIONS + HARD_QUESTIONS

    for question in all_questions:
        question_text, options, correct_answer, _ = question
        assert correct_answer in options, (
            f"Correct answer not in options for question: {question_text}"
        )
