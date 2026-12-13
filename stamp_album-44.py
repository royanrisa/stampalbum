# === Stage 44: Журнал действий ===
# Project: StampAlbum
import logging
import sys


def configure_logging(name="stampalbum", level=logging.INFO,
                      fmt="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
                      datefmt="%Y-%m-%d %H:%M:%S"):
    """Configure logging for the StampAlbum project.

    Args:
        name: Logger name. Defaults to 'stampalbum'.
        level: Minimum level to emit. Defaults to logging.INFO.
        fmt: Log record format string.
        datefmt: Date format used in the format string.

    Returns:
        The configured logger instance.
    """
    logger = logging.getLogger(name)
    logger.setLevel(level)

    if not logger.handlers:
        handler = logging.StreamHandler(sys.stdout)
        handler.setLevel(level)
        handler.setFormatter(logging.Formatter(fmt=fmt, datefmt=datefmt))
        logger.addHandler(handler)

    logger.propagate = False
    return logger


def get_logger(name="stampalbum"):
    """Return a child logger for a given component name.

    Args:
        name: Component name, e.g. 'stampalbum.exchange'.

    Returns:
        A child logger instance.
    """
    return logging.getLogger(name)


def log_action(logger, action, details):
    """Log a single user action with a structured message.

    Args:
        logger: Logger instance to use.
        action: Short description of the performed action.
        details: Additional context about the action.

    Returns:
        The formatted log message string.
    """
    message = f"{action}: {details}"
    logger.info(message)
    return message


def log_event(logger, event, severity="info"):
    """Log an event at the given severity level.

    Args:
        logger: Logger instance to use.
        event: Description of the event.
        severity: One of 'debug', 'info', 'warning', 'error', 'critical'.

    Returns:
        The numeric severity value.
    """
    severity_map = {
        "debug": logging.DEBUG,
        "info": logging.INFO,
        "warning": logging.WARNING,
        "error": logging.ERROR,
        "critical": logging.CRITICAL,
    }
    level = severity_map.get(severity, logging.INFO)
    logger.log(level, event)
    return level
