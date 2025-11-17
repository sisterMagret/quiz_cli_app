import json
from unittest.mock import patch

import pytest

from src.models import Player, Question
from src.services.quiz_engine import QuizEngine


@pytest.fixture
def sample_questions():
    """Fixture providing a list of sample questions."""
    return [
        Question(
            "Capital of France?",
            ["Paris", "Rome", "Berlin", "Madrid"],
            "Paris",
            "Paris is the capital of France",
        ),
        Question("5 + 5?", ["8", "9", "10", "11"], "10", "Basic addition"),
        Question(
            "Largest planet?",
            ["Mars", "Jupiter", "Saturn", "Earth"],
            "Jupiter",
            "Jupiter is the largest",
        ),
        Question(
            "Capital of France?",
            ["Paris", "Rome", "Berlin", "Madrid"],
            "Paris",
            "Paris is the capital of France",
        ),
        Question("5 + 5?", ["8", "9", "10", "11"], "10", "Basic addition"),
        Question(
            "Largest planet?",
            ["Mars", "Jupiter", "Saturn", "Earth"],
            "Jupiter",
            "Jupiter is the largest",
        ),
        Question(
            "Capital of France?",
            ["Paris", "Rome", "Berlin", "Madrid"],
            "Paris",
            "Paris is the capital of France",
        ),
        Question("5 + 5?", ["8", "9", "10", "11"], "10", "Basic addition"),
        Question(
            "Largest planet?",
            ["Mars", "Jupiter", "Saturn", "Earth"],
            "Jupiter",
            "Jupiter is the largest",
        ),
        Question(
            "Capital of France?",
            ["Paris", "Rome", "Berlin", "Madrid"],
            "Paris",
            "Paris is the capital of France",
        ),
        Question("5 + 5?", ["8", "9", "10", "11"], "10", "Basic addition"),
        Question(
            "Largest planet?",
            ["Mars", "Jupiter", "Saturn", "Earth"],
            "Jupiter",
            "Jupiter is the largest",
        ),
        Question(
            "Capital of France?",
            ["Paris", "Rome", "Berlin", "Madrid"],
            "Paris",
            "Paris is the capital of France",
        ),
        Question("5 + 5?", ["8", "9", "10", "11"], "10", "Basic addition"),
        Question(
            "Largest planet?",
            ["Mars", "Jupiter", "Saturn", "Earth"],
            "Jupiter",
            "Jupiter is the largest",
        ),
        Question(
            "Capital of France?",
            ["Paris", "Rome", "Berlin", "Madrid"],
            "Paris",
            "Paris is the capital of France",
        ),
        Question("5 + 5?", ["8", "9", "10", "11"], "10", "Basic addition"),
        Question(
            "Largest planet?",
            ["Mars", "Jupiter", "Saturn", "Earth"],
            "Jupiter",
            "Jupiter is the largest",
        ),
        Question(
            "Capital of France?",
            ["Paris", "Rome", "Berlin", "Madrid"],
            "Paris",
            "Paris is the capital of France",
        ),
        Question("5 + 5?", ["8", "9", "10", "11"], "10", "Basic addition"),
        Question(
            "Largest planet?",
            ["Mars", "Jupiter", "Saturn", "Earth"],
            "Jupiter",
            "Jupiter is the largest",
        ),
    ]


@pytest.fixture
def quiz_engine(sample_questions):
    """Fixture providing a QuizEngine instance with sample questions."""
    return QuizEngine(sample_questions)


def test_load_questions(tmp_path):
    """Test loading questions from a JSON file."""
    questions_data = [
        {
            "text": "1+1?",
            "options": ["1", "2", "3"],
            "correct_answer": "2",
            "explanation": "Basic math",
        },
        {
            "text": "Capital of Japan?",
            "options": ["Seoul", "Tokyo", "Beijing"],
            "correct_answer": "Tokyo",
            "explanation": "Tokyo is the capital",
        },
    ]

    file = tmp_path / "questions.json"
    with open(file, "w") as f:
        json.dump(questions_data, f)

    loaded = QuizEngine.load_questions(str(file))
    assert len(loaded) == 2
    assert loaded[0].text == "1+1?"
    assert loaded[0].correct_answer == "2"
    assert loaded[1].text == "Capital of Japan?"
    assert loaded[1].correct_answer == "Tokyo"


def test_load_questions_file_not_found():
    """Test handling of non-existent questions file."""
    with pytest.raises(FileNotFoundError):
        QuizEngine.load_questions("nonexistent.json")


def test_load_questions_invalid_json(tmp_path):
    """Test handling of invalid JSON file."""
    file = tmp_path / "invalid.json"
    file.write_text("invalid json content")

    with pytest.raises(json.JSONDecodeError):
        QuizEngine.load_questions(str(file))


def test_init_with_empty_questions():
    """Test initialization with empty question list."""
    with pytest.raises(ValueError, match="Questions list cannot be empty"):
        QuizEngine([])


def test_init_with_invalid_questions():
    """Test initialization with invalid question types."""
    with pytest.raises(TypeError, match="All items must be Question instances"):
        QuizEngine(["not a question", 123])


def test_quiz_initialization(quiz_engine, sample_questions):
    """Test proper quiz engine initialization."""
    assert len(quiz_engine.questions) == len(sample_questions)
    assert all(isinstance(q, Question) for q in quiz_engine.questions)


@patch("builtins.input")
@patch("builtins.print")
def test_select_question_count_invalid_inputs(mock_print, mock_input, quiz_engine):
    """Test select_question_count with various invalid inputs."""
    # Test with non-numeric input, out of range inputs, then valid input
    mock_input.side_effect = ["abc", "0", f"{len(quiz_engine.questions) + 1}", "10"]

    count = quiz_engine.select_question_count()
    assert count == 10

    # Verify error messages
    print_calls = [str(call) for call in mock_print.call_args_list]
    assert any("Invalid input" in call for call in print_calls)
    assert any("Please enter a number between" in call for call in print_calls)


@patch("builtins.input")
def test_run_quiz_for_player(mock_input, quiz_engine):
    """Test running a quiz for a player with mocked inputs."""
    # First input is for question count, followed by 10 answers
    mock_input.side_effect = ["10"] + ["1"] * 10  # 10 questions, selecting first option for each
    player = Player("Test Player")

    # Use a fixed set of questions for consistent testing
    original_questions = quiz_engine.questions
    quiz_engine.questions = [
        Question("Q1", ["A", "B", "C", "D"], "A", "E1"),
        Question("Q2", ["A", "B", "C", "D"], "B", "E2"),
        Question("Q3", ["A", "B", "C", "D"], "C", "E3"),
    ] * 7  # This ensures we have at least 21 questions

    try:
        quiz_engine.run_quiz_for_player(player)
        assert len(player._answer_history) == 10, (
            f"Expected 10 answers, got {len(player._answer_history)}"
        )
        assert isinstance(player.score, int)
        assert player.score >= 0
    finally:
        # Restore original questions
        quiz_engine.questions = original_questions


def test_get_question_display(quiz_engine):
    """Test question display format."""
    question = quiz_engine.questions[0]
    display = quiz_engine._get_question_display(question)

    assert question.text in display
    for i, option in enumerate(question.options, 1):
        assert f"{i}. {option}" in display


@patch("builtins.input")
def test_get_player_answer(mock_input, quiz_engine):
    """Test getting and validating player answers."""
    mock_input.return_value = "1"
    question = quiz_engine.questions[0]

    answer = quiz_engine._get_player_answer(question)
    assert answer in question.options


@patch("builtins.input")
def test_get_player_answer_retry_on_invalid(mock_input, quiz_engine):
    """Test retry behavior for invalid answers."""
    mock_input.side_effect = ["invalid", "0", "5", "1"]  # First three invalid, then valid
    question = quiz_engine.questions[0]

    answer = quiz_engine._get_player_answer(question)
    assert answer in question.options
    assert mock_input.call_count > 1


def test_question_ordering(quiz_engine, sample_questions):
    """Test that questions maintain their order."""
    for i, question in enumerate(quiz_engine.questions):
        assert question == sample_questions[i]


@pytest.mark.parametrize(
    "input_value,expected_option",
    [
        ("1", 0),  # First option
        ("2", 1),  # Second option
        ("3", 2),  # Third option
        ("4", 3),  # Fourth option
    ],
)
@patch("builtins.input")
def test_answer_mapping(mock_input, quiz_engine, input_value, expected_option):
    """Test mapping of numeric inputs to options."""
    mock_input.return_value = input_value
    question = quiz_engine.questions[0]

    answer = quiz_engine._get_player_answer(question)
    assert answer == question.options[expected_option]


@patch("builtins.print")
def test_display_question_feedback(mock_print, quiz_engine):
    """Test feedback display for correct and incorrect answers."""
    question = quiz_engine.questions[0]

    # Test correct answer feedback
    quiz_engine._display_answer_feedback(question, True)
    assert any("✅ Correct!" in str(call) for call in mock_print.call_args_list)

    mock_print.reset_mock()

    # Test incorrect answer feedback
    quiz_engine._display_answer_feedback(question, False)
    assert any("❌ Incorrect!" in str(call) for call in mock_print.call_args_list)


@patch("builtins.print")
def test_display_incorrect_answers_none_wrong(mock_print, quiz_engine):
    """Test displaying incorrect answers when all answers are correct."""
    player = Player("Perfect")
    for q in quiz_engine.questions[:3]:
        player.record_answer(q.text, True)

    quiz_engine.display_incorrect_answers(player)
    assert any("Perfect score! 🎉" in str(call) for call in mock_print.call_args_list)


@patch("builtins.print")
def test_display_incorrect_answers_some_wrong(mock_print, quiz_engine):
    """Test displaying incorrect answers with mixed results."""
    player = Player("Mixed")
    # Record mix of correct and incorrect answers with question details
    questions = quiz_engine.questions[:3]
    answers = [(q.text, i % 2 == 0) for i, q in enumerate(questions)]
    for (q_text, correct), question in zip(answers, questions, strict=True):
        player.record_answer(q_text, correct, question.correct_answer, question.explanation)

    quiz_engine.display_incorrect_answers(player)
    print_calls = [str(call) for call in mock_print.call_args_list]
    assert any("Incorrect answers:" in call for call in print_calls)
    wrong_questions = [q for q, correct in answers if not correct]
    for q in wrong_questions:
        assert any(q in call for call in print_calls)

    # Check that correct answers are shown for incorrect questions
    for (_q_text, correct), question in zip(answers, questions, strict=True):
        if not correct:
            assert any(question.correct_answer in call for call in print_calls)


@patch("builtins.print")
def test_display_incorrect_answers_with_explanations(mock_print, quiz_engine):
    """Test displaying incorrect answers shows correct answers and explanations."""
    player = Player("TestPlayer")

    # Use specific questions with explanations
    question1 = quiz_engine.questions[0]
    question2 = quiz_engine.questions[1] if len(quiz_engine.questions) > 1 else question1

    # Record one correct and one incorrect answer
    player.record_answer(question1.text, True, question1.correct_answer, question1.explanation)
    player.record_answer(question2.text, False, question2.correct_answer, question2.explanation)

    quiz_engine.display_incorrect_answers(player)
    print_calls = [str(call) for call in mock_print.call_args_list]

    # Should show "Incorrect answers:" header
    assert any("Incorrect answers:" in call for call in print_calls)

    # Should show the incorrect question text
    assert any(question2.text in call for call in print_calls)

    # Should show the correct answer
    assert any(f"Correct answer: {question2.correct_answer}" in call for call in print_calls)

    # Should show explanation if present
    if question2.explanation:
        assert any(f"Explanation: {question2.explanation}" in call for call in print_calls)


@patch("builtins.input")
@patch("builtins.print")
def test_run_quiz_error_handling(mock_print, mock_input, quiz_engine):
    """Test error handling in run_quiz_for_player."""
    # Mock selecting 10 questions (minimum required), then invalid input followed by valid input
    mock_input.side_effect = [
        "10",  # Select minimum required questions
        "invalid",
        "1",  # First question: invalid then valid
        "5",
        "2",  # Second question: out of range then valid
        "1",
        "1",
        "1",
        "1",
        "1",  # Remaining questions
        "1",
        "1",
        "1",  # Complete 10 questions
    ]
    player = Player("Tester")

    # Use a fixed set of questions for consistent testing
    original_questions = quiz_engine.questions
    quiz_engine.questions = [
        Question("Q1", ["A", "B", "C", "D"], "A", "E1"),
        Question("Q2", ["A", "B", "C", "D"], "B", "E2"),
        Question("Q3", ["A", "B", "C", "D"], "C", "E3"),
    ] * 7

    try:
        quiz_engine.run_quiz_for_player(player)

        # Verify error handling
        print_calls = [str(call) for call in mock_print.call_args_list]
        assert any("Please enter a number between 1 and 4" in call for call in print_calls)

        # Verify quiz completed despite errors
        assert len(player._answer_history) == 10  # Should have answered all questions
        assert any("total score:" in str(call) for call in mock_print.call_args_list)
    finally:
        # Restore original questions
        quiz_engine.questions = original_questions


@patch("builtins.input")
@patch("builtins.print")
def test_run_quiz_continue_after_error(mock_print, mock_input, quiz_engine):
    """Test that quiz continues after an error in run_quiz_for_player."""
    # Mock inputs: 10 questions (minimum), with multiple errors on first question
    mock_input.side_effect = [
        "10",  # Select minimum required questions
        "invalid",  # First question: invalid input
        "5",  # Out of range
        "-1",  # Invalid input
        "1",  # Valid answer for first question
        "1",
        "1",
        "1",
        "1",
        "1",  # Answers for questions 2-6
        "1",
        "1",
        "1",
        "1",  # Answers for questions 7-10
    ]
    player = Player("ErrorTester")

    # Use a fixed set of questions for consistent testing
    original_questions = quiz_engine.questions
    quiz_engine.questions = [
        Question("Q1", ["A", "B", "C", "D"], "A", "E1"),
        Question("Q2", ["A", "B", "C", "D"], "B", "E2"),
        Question("Q3", ["A", "B", "C", "D"], "C", "E3"),
    ] * 7

    try:
        quiz_engine.run_quiz_for_player(player)

        # Verify error handling and completion
        print_calls = [str(call) for call in mock_print.call_args_list]
        assert any("Please enter a number between 1 and 4" in call for call in print_calls)

        # Should have completed all questions despite errors on first question
        assert len(player._answer_history) == 10
        assert any("total score:" in str(call) for call in mock_print.call_args_list)
    finally:
        # Restore original questions
        quiz_engine.questions = original_questions
