import pytest

from src.models import Player
from src.services.scoreboard import Scoreboard


@pytest.fixture
def sample_players():
    """Fixture providing a list of players with different scores."""
    players = [Player("Alice"), Player("Bob"), Player("Charlie"), Player("David")]

    # Set up different scores
    for i, player in enumerate(players):
        player.record_answer(f"Q{i + 1}", True)  # One correct answer each
        for j in range(i):  # Add additional correct answers based on index
            player.record_answer(f"Q{j + 10}", True)

    return players


def test_scoreboard_display_summary(capsys):
    """Test basic scoreboard display with two players."""
    p1 = Player("A")
    p1.record_answer("Q1", True)
    p1.record_answer("Q2", True)

    p2 = Player("B")
    p2.record_answer("Q1", True)

    Scoreboard.display_summary([p1, p2])
    output = capsys.readouterr().out

    assert "A" in output and "B" in output
    assert "Average Score" in output
    assert "2" in output  # p1's score
    assert "1" in output  # p2's score


def test_scoreboard_empty_players(capsys):
    """Test scoreboard display with empty player list."""
    Scoreboard.display_summary([])
    output = capsys.readouterr().out
    assert "No players to display" in output


def test_scoreboard_single_player(capsys):
    """Test scoreboard display with a single player."""
    player = Player("Solo")
    player.record_answer("Q1", True)
    player.record_answer("Q2", False)

    Scoreboard.display_summary([player])
    output = capsys.readouterr().out

    assert "Solo" in output
    assert "1" in output  # Score
    assert "Average Score: 1.0" in output


def test_scoreboard_ordering(capsys, sample_players):
    """Test that players are displayed in order of descending scores."""
    Scoreboard.display_summary(sample_players)
    output = capsys.readouterr().out

    # Split output into lines and filter for player lines
    player_lines = [
        line for line in output.split("\n") if any(p.name in line for p in sample_players)
    ]

    # Extract scores using regex - format is "N. Name: X (X/Y)"
    import re

    scores = []
    for line in player_lines:
        if line.strip():
            match = re.search(r": (\d+) \(", line)
            if match:
                scores.append(int(match.group(1)))

    assert scores == sorted(scores, reverse=True)


def test_scoreboard_with_tied_scores(capsys):
    """Test scoreboard display with players having tied scores."""
    players = [Player("A"), Player("B"), Player("C")]

    # Give all players the same score
    for player in players:
        player.record_answer("Q1", True)
        player.record_answer("Q2", True)

    Scoreboard.display_summary(players)
    output = capsys.readouterr().out

    assert output.count("2") >= 3  # All players should show score of 2
    assert "Average Score: 2.0" in output


def test_scoreboard_formatting(capsys):
    """Test the formatting of the scoreboard output."""
    player = Player("TestPlayer")
    player.record_answer("Q1", True)

    Scoreboard.display_summary([player])
    output = capsys.readouterr().out

    # Check for proper sectioning
    assert "=== Quiz Results ===" in output
    assert "Player Rankings:" in output
    assert "Statistics:" in output


def test_scoreboard_statistics(capsys, sample_players):
    """Test the statistical calculations in the scoreboard."""
    Scoreboard.display_summary(sample_players)
    output = capsys.readouterr().out

    # Calculate expected values
    total_players = len(sample_players)
    total_score = sum(p.score for p in sample_players)
    avg_score = total_score / total_players

    # Verify statistics
    assert f"Total Players: {total_players}" in output
    assert f"Average Score: {avg_score:.1f}" in output


def test_scoreboard_zero_scores(capsys):
    """Test scoreboard display with players having zero scores."""
    players = [Player("Zero1"), Player("Zero2")]
    Scoreboard.display_summary(players)
    output = capsys.readouterr().out

    assert "Zero1" in output and "Zero2" in output
    assert output.count("0") >= 2  # Both players should show zero score
    assert "Average Score: 0.0" in output


@pytest.mark.parametrize("player_count", [5, 10, 20])
def test_scoreboard_various_sizes(capsys, player_count):
    """Test scoreboard with different numbers of players."""
    players = [Player(f"Player{i}") for i in range(player_count)]
    for i, player in enumerate(players):
        for _ in range(i % 3):  # Give varying scores
            player.record_answer(f"Q{i}", True)

    Scoreboard.display_summary(players)
    output = capsys.readouterr().out

    assert all(f"Player{i}" in output for i in range(player_count))
    assert f"Total Players: {player_count}" in output
