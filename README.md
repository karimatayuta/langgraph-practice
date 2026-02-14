# Python Boilerplate

A modern Python boilerplate project with Pydantic V2, httpx, structured logging, and mise task runner.

## Features

- **Python 3.11+** with modern type hints
- **UV** for fast dependency management
- **Pydantic V2** for data validation and settings management
- **httpx** for async/sync HTTP client with **tenacity** retry logic
- **Pytest** with **pytest-xdist** (parallel) and **pytest-asyncio** (async)
- **Rich** for beautiful terminal output
- **TQDM** for progress bars
- **Loguru** for structured logging with file rotation
- **Typer** for CLI framework
- **Ruff** for linting and formatting
- **ty** + **Pyright** for type checking
- **mise** for task running
- **Pre-commit** hooks for code quality

## Prerequisites

- Python 3.11+
- [UV](https://docs.astral.sh/uv/) package manager
- [mise](https://mise.jdx.dev/) (optional, for task runner)

## Quick Start

### 1. Install UV (if not already installed)

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

### 2. Clone and Setup

```bash
git clone <repository-url>
cd python-boilerplate

# Install dependencies (production + dev)
uv sync
```

### 3. Configure Environment

```bash
cp .env.example .env
# Edit .env with your settings
```

### 4. Run the Application

```bash
# Run main entry point
uv run python src/main.py

# Run CLI
uv run python src/cli.py --help
uv run python src/cli.py hello --name=Claude
uv run python src/cli.py info
```

### 5. Run Tests

```bash
# Run tests (parallel with pytest-xdist)
uv run pytest -v

# Run tests with coverage
uv run pytest --cov=src --cov-report=term-missing
```

### 6. Install Pre-commit Hooks

```bash
uv run pre-commit install
uv run pre-commit run --all-files
```

## Project Structure

```
python-boilerplate/
├── src/                       # Source directory
│   ├── main.py                # Entry point
│   ├── cli.py                 # Typer CLI commands
│   ├── config.py              # Pydantic settings
│   ├── logger.py              # Loguru logging configuration
│   ├── models/                # Pydantic models
│   │   └── base.py
│   └── http/                  # HTTP client module
│       └── client.py          # httpx with tenacity retry
├── tests/                     # Test suite
│   ├── conftest.py
│   ├── test_cli.py
│   ├── test_http.py
│   └── test_main.py
├── pyproject.toml             # Project configuration
├── mise.toml                  # Task runner configuration
├── .pre-commit-config.yaml    # Pre-commit hooks
├── .env.example               # Environment variables template
└── README.md
```

## Development

### Task Runner (mise)

This project uses [mise](https://mise.jdx.dev/) for common development tasks:

```bash
# Testing
mise run test            # Run tests (parallel)
mise run test-cov        # Run tests with coverage report
mise run test-fast       # Run tests, stop at first failure

# Linting & Formatting
mise run lint            # Check code style with ruff
mise run lint-fix        # Fix code style issues
mise run format          # Format code with ruff
mise run format-check    # Check code formatting (CI)

# Type Checking
mise run type-ty         # Run ty type checker (fast, dev feedback)
mise run type-pyright    # Run Pyright type checker (thorough)
mise run type            # Run both type checkers

# Combined Tasks
mise run check           # Run lint + type + test
mise run all             # Run format + lint-fix + type + test
mise run ci              # Simulate CI/CD pipeline

# List all available tasks
mise tasks
```

> **Note:** If mise is not installed, all tasks can be run directly with `uv run`:
>
> ```bash
> uv run pytest -v
> uv run ruff check src tests
> uv run ty check
> uv run pyright src
> ```

### Type Checking

This project uses two type checkers:

- **ty** (Astral) -- Extremely fast, good for development iteration. Still in beta; may miss some issues.
- **Pyright** (Microsoft) -- Mature and thorough. Used for CI verification.

```bash
mise run type-ty         # Fast check during development
mise run type-pyright    # Thorough check before commit/CI
mise run type            # Run both
```

### Adding Dependencies

```bash
# Production dependency
uv add package-name

# Development dependency
uv add --group dev package-name
```

## License

MIT
