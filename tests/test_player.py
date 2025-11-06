import pytest

from src.models import Player


def test_player_initialization():
    """Test basic player initialization with valid name."""
    player = Player("Sister Magret")
    assert player.name == "Sister Magret"
    assert player.score == 0
    assert player.answers == {}


def test_player_name_stripping():
    """Test that player names are properly stripped of whitespace."""
    player = Player("  John Doe  ")
    assert player.name == "John Doe"


def test_empty_name_raises():
    """Test that empty names raise ValueError."""
    with pytest.raises(ValueError, match="Player name cannot be empty"):
        Player("   ")


def test_none_name_raises():
    """Test that None names raise TypeError."""
    with pytest.raises(TypeError, match="Player name must be a string"):
        Player(None)


def test_invalid_name_type_raises():
    """Test that non-string names raise TypeError."""
    with pytest.raises(TypeError, match="Player name must be a string"):
        Player(123)


def test_record_correct_answer():
    """Test recording a correct answer."""
    player = Player("John")
    player.record_answer("Q1", True)
    assert player.score == 1
    assert player.answers["Q1"] is True


def test_record_incorrect_answer():
    """Test recording an incorrect answer."""
    player = Player("John")
    player.record_answer("Q1", False)
    assert player.score == 0
    assert player.answers["Q1"] is False


def test_multiple_answers():
    """Test recording multiple answers."""
    player = Player("John")
    expected_answers = {"Q1": True, "Q2": False, "Q3": True, "Q4": True}

    for qid, correct in expected_answers.items():
        player.record_answer(qid, correct)

    assert player.score == 3  # 3 correct answers
    assert player.answers == expected_answers


def test_answer_overwrite():
    """Test that recording an answer for the same question overwrites previous answer."""
    player = Player("John")
    player.record_answer("Q1", True)
    assert player.score == 1

    player.record_answer("Q1", False)
    assert player.score == 0
    assert player.answers["Q1"] is False


def test_str_representation():
    """Test the string representation of a player."""
    player = Player("John Doe")
    player.record_answer("Q1", True)
    player.record_answer("Q2", False)
    expected_str = "Player: John Doe, Score: 1"
    assert str(player) == expected_str


def test_repr_representation():
    """Test the repr representation of a player."""
    player = Player("John Doe")
    expected_repr = "Player(name='John Doe')"
    assert repr(player) == expected_repr


def test_player_equality():
    """Test player equality comparison."""
    player1 = Player("John")
    player2 = Player("John")
    player3 = Player("Jane")

    assert player1 == player2
    assert player1 != player3
    assert player1 != "John"  # Compare with non-Player type


def test_score_property():
    """Test that score property accurately reflects correct answers."""
    player = Player("John")
    answers_data = [("Q1", True), ("Q2", False), ("Q3", True), ("Q4", False), ("Q5", True)]
    answers_so_far = []

    for qid, correct in answers_data:
        answers_so_far.append((qid, correct))
        player.record_answer(qid, correct)
        expected_score = sum(1 for _, is_correct in answers_so_far if is_correct)
        assert player.score == expected_score
