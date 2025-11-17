# Quiz Game 🎯

A console-based multi-user quiz game built with Python that offers an interactive and educational experience with diverse question categories and comprehensive scoring.

## 📋 Table of Contents

- [Features](#-features)
- [Project Structure](#-project-structure)
- [Requirements](#-requirements)
- [Setup](#-setup)
- [Running the Game](#-running-the-game)
- [Running Tests](#-running-tests)
- [Game Features](#-game-features)
- [Question Categories](#-question-categories)
- [Development](#-development)
- [Contributing](#-contributing)

## ✨ Features

### Core Game Features

- **Multi-User Support**: Multiple players can take turns playing
- **Customizable Question Count**: Choose between 10 and total available questions
- **Real-time Feedback**: Immediate answer validation with explanations
- **Comprehensive Scoring**: Track correct/incorrect answers with detailed scoring
- **Failed Questions Review**: Shows incorrect answers with correct solutions and explanations
- **Interactive Scoreboard**: Final summary comparing all players' performance

### Technical Features

- **Robust Error Handling**: Graceful handling of invalid inputs and edge cases
- **Comprehensive Test Suite**: 70+ tests with 89% code coverage
- **Modular Architecture**: Clean separation of concerns with models, services, and utilities
- **Type Hints**: Full type annotation for better code quality
- **Linting & Formatting**: Ruff integration for code quality maintenance

### Educational Features

- **Diverse Question Database**: 100+ questions across multiple categories
- **Difficulty Levels**: Easy, Medium, and Hard questions
- **Detailed Explanations**: Learn from mistakes with comprehensive explanations
- **Multiple Choice Format**: 4 options per question for balanced difficulty

## 🏗️ Project Structure

```
quiz_game/
├── README.md                    # Project documentation
├── main.py                      # Main entry point
├── pyproject.toml              # Project configuration and dependencies
│
├── src/                        # Source code
│   ├── __init__.py
│   ├── data/
│   │   └── questions.json      # Question database (100+ questions)
│   ├── models/
│   │   ├── __init__.py
│   │   ├── player.py          # Player model with scoring logic
│   │   └── question.py        # Question model with validation
│   ├── services/
│   │   ├── __init__.py
│   │   ├── quiz_engine.py     # Core game logic and flow control
│   │   └── scoreboard.py      # Multi-player scoring and statistics
│   └── utils/
│       ├── __init__.py
│       ├── exceptions.py      # Custom exception classes
│       └── generate_questions.py  # Question generation utilities
│
└── tests/                      # Comprehensive test suite
    ├── test_player.py         # Player model tests
    ├── test_question.py       # Question model tests
    ├── test_quiz_engine.py    # Game engine tests
    ├── test_scoreboard.py     # Scoreboard tests
    └── test_generate_questions.py  # Question generation tests
```

## 📋 Requirements

- **Python**: 3.13 or higher
- **Dependencies**: Listed in `pyproject.toml`
  - `pytest>=7.0.0` - Testing framework
  - `pytest-cov>=4.0.0` - Test coverage reporting
  - `ruff>=0.1.0` - Linting and formatting

## 🚀 Setup

### Option 1: Using uv (Recommended)

1. **Clone the repository:**

   ```bash
   git clone <repository-url>
   cd quiz_game
   ```

2. **Install using uv:**

   ```bash
   uv sync
   ```

### Option 2: Using pip

1. **Clone the repository:**

   ```bash
   git clone origin git@github.com:sisterMagret/quiz_cli_app.gitm[]
   cd quiz_game
   ```

2. **Create and activate virtual environment:**

   ```bash
   python -m venv .venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   ```

3. **Install the project:**

   ```bash
   pip install -e .
   ```

## 🎮 Running the Game

### Start the Quiz Game

```bash
# Using uv
uv run python main.py

# Or directly with Python
python main.py
```

### Game Flow

1. **Enter Player Name**: Input your name (or 'exit'/'q' to quit)
2. **Select Question Count**: Choose how many questions to answer (10 minimum)
3. **Answer Questions**: Select from 4 multiple-choice options (1-4)
4. **Review Results**: See immediate feedback and final score
5. **Failed Questions Review**: Review incorrect answers with correct solutions
6. **Multiple Players**: Add more players or view final scoreboard

### Example Gameplay

```
Enter your name (or 'exit', 'q' to quit): Alice

Welcome, Alice! Let's start your quiz.

Enter number of questions (10–100): 15

Question 1: What is the capital of France?
1. London
2. Paris
3. Rome
4. Berlin
Your answer (1-4): 2
✅ Correct!
Explanation: Paris is the capital and most populous city of France.

[... more questions ...]

Alice, your total score: 12/15

Incorrect answers:
 - What is 2 + 2?
   Correct answer: 4
   Explanation: Basic arithmetic: 2 + 2 = 4

Is there another player? (y/n): n

=== FINAL SCOREBOARD ===
1. Alice: 12/15 (80.0%)
```

## 🧪 Running Tests

### Run All Tests

```bash
# Using uv with coverage
uv run pytest --cov=src tests/ --cov-report=term-missing

# Or just run tests
uv run pytest tests/ -v
```

### Run Specific Test Categories

```bash
# Test specific components
uv run pytest tests/test_player.py -v
uv run pytest tests/test_quiz_engine.py -v
uv run pytest tests/test_scoreboard.py -v

# Test with coverage for specific file
uv run pytest tests/test_player.py --cov=src/models/player.py --cov-report=term-missing
```

### Test Coverage Report

The project maintains **89% test coverage** across all modules:

- **Player Model**: 100% coverage
- **Question Model**: 98% coverage  
- **Quiz Engine**: 96% coverage
- **Scoreboard**: 100% coverage
- **Utilities**: Various coverage levels

## 🎲 Game Features

### Intelligent Question Selection

- **Random Sampling**: Questions are randomly selected from the database
- **No Duplicates**: Ensures unique questions in each game session
- **Shuffle Options**: Answer options are displayed in random order

### Advanced Scoring System

- **Real-time Scoring**: Score updates with each question
- **Answer History**: Tracks all responses including overwrites
- **Detailed Statistics**: Comprehensive performance metrics

### Error Handling & Validation

- **Input Validation**: Robust handling of invalid user inputs
- **Graceful Recovery**: Game continues despite errors
- **User-Friendly Messages**: Clear error messages and guidance

### Educational Value

- **Immediate Feedback**: Know if you're right or wrong instantly
- **Explanation System**: Learn why answers are correct/incorrect
- **Failed Questions Review**: Comprehensive review of mistakes
- **Progress Tracking**: Monitor improvement across sessions

## 📚 Question Categories

The game includes **100+ questions** across diverse categories:

- **🏛️ History**: Historical events, dates, and figures
- **🔬 Science**: Physics, chemistry, biology, and general science
- **🌍 Geography**: Countries, capitals, landmarks, and natural features
- **📖 Literature**: Famous works, authors, and literary knowledge
- **⚽ Sports**: Sports facts, records, and general knowledge
- **🌿 Nature**: Animals, plants, and natural phenomena
- **💻 Technology**: Inventions, discoveries, and technological advances
- **🎭 Pop Culture**: Entertainment, arts, and cultural knowledge
- **🧠 Logic & Reasoning**: Logical thinking and problem-solving
- **🌐 World Affairs**: Current and historical global topics

### Difficulty Levels

- **Easy**: Basic knowledge questions suitable for all ages
- **Medium**: Intermediate difficulty requiring some specific knowledge
- **Hard**: Advanced questions for quiz enthusiasts and experts

## 🛠️ Development

### Code Quality Tools

```bash
# Run linting
uv run ruff check src/ tests/

# Auto-fix issues
uv run ruff check src/ tests/ --fix

# Format code
uv run ruff format src/ tests/
```

### Project Configuration

The project uses `pyproject.toml` for configuration:

- **Build System**: Hatchling for package building
- **Testing**: pytest with coverage reporting
- **Linting**: Ruff for code quality
- **Coverage**: Detailed coverage reporting with exclusions

### Adding New Questions

Questions are stored in `src/data/questions.json`. Each question follows this structure:

```json
{
  "id": "unique-uuid",
  "category": "Science",
  "difficulty": "medium",
  "text": "What is the chemical symbol for gold?",
  "options": ["Au", "Ag", "Fe", "Cu"],
  "correct_answer": "Au",
  "explanation": "Au comes from the Latin word 'aurum' meaning gold."
}
```

### Architecture Overview

- **Models**: Data structures (`Player`, `Question`)
- **Services**: Business logic (`QuizEngine`, `Scoreboard`)  
- **Utils**: Helper functions and utilities
- **Tests**: Comprehensive test coverage for all components

## 🤝 Contributing

1. **Fork the repository**
2. **Create a feature branch**: `git checkout -b feature/amazing-feature`
3. **Make your changes** with proper tests
4. **Run the test suite**: `uv run pytest tests/ -v`
5. **Check code quality**: `uv run ruff check src/ tests/`
6. **Commit your changes**: `git commit -m 'Add amazing feature'`
7. **Push to the branch**: `git push origin feature/amazing-feature`
8. **Open a Pull Request**

### Development Guidelines

- Maintain or improve test coverage (currently 89%)
- Follow existing code style and patterns
- Add docstrings for new functions and classes
- Include tests for new functionality
- Update documentation as needed

---

**Enjoy the Quiz Game!** 🎉 Test your knowledge, learn something new, and have fun!

For issues or questions, please open an issue in the repository.
