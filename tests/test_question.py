import pytest

from src.models import Question


def test_question_initialization():
    """Test basic question initialization with valid parameters."""
    question = Question("What is 2+2?", ["3", "4", "5", "6"], "4", "It's basic arithmetic")
    assert question.text == "What is 2+2?"
    assert question.options == ["3", "4", "5", "6"]
    assert question.correct_answer == "4"
    assert question.explanation == "It's basic arithmetic"


def test_question_initialization_minimal():
    """Test question initialization with minimal parameters."""
    question = Question("What is 2+2?", ["3", "4", "5", "6"], "4")
    assert question.text == "What is 2+2?"
    assert question.options == ["3", "4", "5", "6"]
    assert question.correct_answer == "4"
    assert question.explanation == ""


def test_empty_text_raises():
    """Test that empty question text raises ValueError."""
    with pytest.raises(ValueError, match="Question text cannot be empty"):
        Question("", ["1", "2"], "1")


def test_empty_options_raises():
    """Test that empty options list raises ValueError."""
    with pytest.raises(ValueError, match="Question must have at least 2 options"):
        Question("Test?", [], "1")


def test_too_few_options_raises():
    """Test that having only one option raises ValueError."""
    with pytest.raises(ValueError, match="Question must have at least 2 options"):
        Question("Test?", ["1"], "1")


def test_correct_answer_not_in_options_raises():
    """Test that correct answer must be in options."""
    with pytest.raises(ValueError, match="Correct answer must be one of the options"):
        Question("Test?", ["1", "2"], "3")


def test_duplicate_options_raises():
    """Test that duplicate options raise ValueError."""
    with pytest.raises(ValueError, match="Options must be unique"):
        Question("Test?", ["1", "1", "2"], "1")


def test_invalid_input_types():
    """Test various invalid input type combinations."""
    with pytest.raises(TypeError):
        Question(123, ["1", "2"], "1")  # Non-string question
    with pytest.raises(TypeError):
        Question("Test?", "not a list", "1")  # Non-list options
    with pytest.raises(TypeError):
        Question("Test?", ["1", "2"], None)  # None correct answer
    with pytest.raises(TypeError):
        Question("Test?", ["1", 2, "3"], "1")  # Non-string option


def test_is_correct_true():
    """Test correct answer validation."""
    question = Question("2+2?", ["3", "4", "5"], "4")
    assert question.is_correct("4") is True


def test_is_correct_false():
    """Test incorrect answer validation."""
    question = Question("2+2?", ["3", "4", "5"], "4")
    assert question.is_correct("3") is False


def test_is_correct_case_sensitive():
    """Test that answer validation is case-sensitive."""
    question = Question("Capital of France?", ["Paris", "London"], "Paris")
    assert question.is_correct("Paris") is True
    assert question.is_correct("paris") is False


def test_str_representation():
    """Test the string representation of a question."""
    question = Question("2+2?", ["3", "4", "5"], "4", "Basic math")
    expected = "Question: 2+2?\nOptions: ['3', '4', '5']"
    assert str(question) == expected


def test_repr_representation():
    """Test the repr representation of a question."""
    question = Question("2+2?", ["3", "4", "5"], "4", "Basic math")
    expected = "Question(text='2+2?', options=['3', '4', '5'], correct_answer='4', explanation='Basic math')"
    assert repr(question) == expected


def test_question_equality():
    """Test question equality comparison."""
    q1 = Question("2+2?", ["3", "4", "5"], "4")
    q2 = Question("2+2?", ["3", "4", "5"], "4")
    q3 = Question("3+3?", ["6", "7", "8"], "6")

    assert q1 == q2
    assert q1 != q3
    assert q1 != "not a question"


@pytest.mark.parametrize(
    "text,options,correct,explanation",
    [
        ("Test?", ["1", "2"], "1", None),
        ("Test?", ["1", "2"], "1", ""),
        ("Test?", ["1", "2"], "1", "Explanation"),
    ],
)
def test_explanation_handling(text, options, correct, explanation):
    """Test different explanation scenarios."""
    if explanation is None:
        question = Question(text, options, correct)
        assert question.explanation == ""
    else:
        question = Question(text, options, correct, explanation)
        assert question.explanation == explanation


def test_option_order_preserved():
    """Test that option order is preserved."""
    options = ["B", "C", "A"]
    question = Question("Test?", options.copy(), "A")
    assert question.options == options  # Order should be exactly as provided


def test_whitespace_handling():
    """Test handling of whitespace in inputs."""
    question = Question("  Test?  ", ["  A  ", "  B  ", "C"], "  A  ", "  Explanation  ")
    assert question.text == "Test?"
    assert question.options == ["A", "B", "C"]
    assert question.correct_answer == "A"
    assert question.explanation == "Explanation"
