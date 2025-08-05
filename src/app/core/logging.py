"""
Logging configuration for the application.
"""
import logging
import sys
from pathlib import Path
from typing import Any, Dict

from loguru import logger

from app.core.config import settings


# Remove default logger
logger.remove()

# Log format
LOG_FORMAT = "{time:YYYY-MM-DD HH:mm:ss} | {level: <8} | {name}:{function}:{line} - {message}"

# JSON format for production
JSON_FORMAT = {
    "time": "{time:YYYY-MM-DD HH:mm:ss}",
    "level": "{level}",
    "logger": "{name}",
    "function": "{function}",
    "line": "{line}",
    "message": "{message}",
    "request_id": "{extra[request_id]}",
}


def setup_logging() -> None:
    """
    Configure logging for the application.
    """
    # Console logging
    if settings.LOG_FORMAT == "json":
        logger.add(
            sys.stdout,
            level=settings.LOG_LEVEL,
            serialize=True,
        )
    else:
        logger.add(
            sys.stdout,
            format=LOG_FORMAT,
            level=settings.LOG_LEVEL,
            colorize=True,
        )
    
    # File logging in production
    if settings.ENVIRONMENT == "production":
        log_dir = Path("logs")
        log_dir.mkdir(exist_ok=True)
        
        logger.add(
            log_dir / "app.log",
            rotation="1 day",
            retention="30 days",
            compression="zip",
            format=LOG_FORMAT,
            level=settings.LOG_LEVEL,
            serialize=settings.LOG_FORMAT == "json",
        )
        
        # Error log file
        logger.add(
            log_dir / "error.log",
            rotation="1 week",
            retention="60 days",
            compression="zip",
            format=LOG_FORMAT,
            level="ERROR",
            serialize=settings.LOG_FORMAT == "json",
        )


# Configure logging on import
setup_logging()


# For compatibility with standard logging
class InterceptHandler(logging.Handler):
    """
    Intercept standard logging messages and redirect to loguru.
    """
    def emit(self, record: logging.LogRecord) -> None:
        # Get corresponding Loguru level if it exists
        try:
            level = logger.level(record.levelname).name
        except ValueError:
            level = record.levelno

        # Find caller from where originated the logged message
        frame, depth = logging.currentframe(), 2
        while frame.f_code.co_filename == logging.__file__:
            frame = frame.f_back
            depth += 1

        logger.opt(depth=depth, exception=record.exc_info).log(
            level, record.getMessage()
        )


# Setup standard logging to use loguru
logging.basicConfig(handlers=[InterceptHandler()], level=0, force=True)