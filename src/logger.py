"""Logging configuration using loguru."""

import sys

from loguru import logger

# Format string for log messages (console)
LOG_FORMAT = (
    "<green>{time:YYYY-MM-DD HH:mm:ss}</green> | "
    "<level>{level: <8}</level> | "
    "<cyan>{name}</cyan>:<cyan>{function}</cyan>:<cyan>{line}</cyan> - "
    "<level>{message}</level>"
)

# Format string for file logs (plain text)
FILE_LOG_FORMAT = (
    "{time:YYYY-MM-DD HH:mm:ss} | {level: <8} | {name}:{function}:{line} - {message}"
)

# JSON format for production/structured logging
JSON_FORMAT = (
    '{"time": "{time:YYYY-MM-DDTHH:mm:ss}", '
    '"level": "{level}", '
    '"logger": "{name}", '
    '"function": "{function}", '
    '"line": {line}, '
    '"message": "{message}"}'
)

# Remove default handler
logger.remove()

# Track if file handler is added
_file_handler_added = False


def setup_logging(
    log_level: str = "INFO",
    log_file: bool = False,
    log_dir: str = "logs",
    json_format: bool = False,
    rotation: str = "10 MB",
    retention: str = "30 days",
) -> None:
    """Configure loguru with console and optional file handlers.

    Args:
        log_level: Minimum log level (DEBUG, INFO, WARNING, ERROR, CRITICAL)
        log_file: Whether to add file logging
        log_dir: Directory for log files
        json_format: Use JSON format for console output
        rotation: Log file rotation size
        retention: How long to keep log files
    """
    global _file_handler_added

    # Remove all existing handlers
    logger.remove()

    # Console handler
    console_format = JSON_FORMAT if json_format else LOG_FORMAT
    logger.add(
        sys.stderr,
        format=console_format,
        level=log_level.upper(),
        enqueue=True,  # Thread-safe logging
    )

    # File handler (optional)
    if log_file:
        from pathlib import Path

        # Create logs directory if it doesn't exist
        log_path = Path(log_dir)
        log_path.mkdir(parents=True, exist_ok=True)

        log_file_path = log_path / "app_{time:YYYY-MM-DD}.log"

        logger.add(
            str(log_file_path),
            format=FILE_LOG_FORMAT,
            level="DEBUG",  # Always log DEBUG to file
            rotation=rotation,
            retention=retention,
            enqueue=True,
        )
        _file_handler_added = True


def set_log_level(level: str) -> None:
    """Set the log level dynamically.

    Args:
        level: Log level (DEBUG, INFO, WARNING, ERROR, CRITICAL)
    """
    logger.remove()
    logger.add(
        sys.stderr,
        format=LOG_FORMAT,
        level=level.upper(),
        enqueue=True,
    )
    # Re-add file handler if it was previously added
    if _file_handler_added:
        logger.add(
            "logs/app_{time:YYYY-MM-DD}.log",
            format=FILE_LOG_FORMAT,
            level="DEBUG",
            rotation="10 MB",
            retention="30 days",
            enqueue=True,
        )


def get_logger():
    """Get the configured logger instance.

    Returns:
        loguru logger instance
    """
    return logger
