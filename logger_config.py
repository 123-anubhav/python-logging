
import os
import logging

from dotenv import load_dotenv
from logging.handlers import (
    RotatingFileHandler,
    TimedRotatingFileHandler
)

load_dotenv()


def get_logger(name=__name__):

    # 1. Read general configuration
    log_level = os.getenv("LOG_LEVEL", "INFO").upper()
    log_directory = os.getenv("LOG_DIRECTORY", "logs")

    log_format = os.getenv(
        "LOG_FORMAT",
        "%(asctime)s - %(name)s - %(levelname)s - "
        "%(filename)s:%(lineno)d - %(message)s"
    )

    # 2. Create log directory
    os.makedirs(log_directory, exist_ok=True)

    # 3. Create logger
    logger = logging.getLogger(name)
    logger.setLevel(getattr(logging, log_level, logging.INFO))

    logger.propagate = False

    # Avoid duplicate handlers
    if logger.handlers:
        return logger

    formatter = logging.Formatter(log_format)

    # ---------------------------------
    # 4. SIZE-BASED LOGGING
    # ---------------------------------

    size_enabled = (
        os.getenv("SIZE_LOG_ENABLED", "True").lower() == "true"
    )

    if size_enabled:

        size_filename = os.getenv(
            "SIZE_LOG_FILENAME", "size_based.log"
        )

        max_bytes = int(
            os.getenv("SIZE_LOG_MAX_BYTES", 1048576)
        )

        backup_count = int(
            os.getenv("SIZE_LOG_BACKUP_COUNT", 5)
        )

        size_handler = RotatingFileHandler(
            filename=os.path.join(log_directory, size_filename),
            maxBytes=max_bytes,
            backupCount=backup_count,
            encoding="utf-8"
        )

        size_handler.setFormatter(formatter)
        logger.addHandler(size_handler)

    # ---------------------------------
    # 5. TIME-BASED LOGGING
    # ---------------------------------

    time_enabled = (
        os.getenv("TIME_LOG_ENABLED", "True").lower() == "true"
    )

    if time_enabled:

        time_filename = os.getenv(
            "TIME_LOG_FILENAME", "time_based.log"
        )

        when = os.getenv("TIME_LOG_WHEN", "midnight")
        interval = int(os.getenv("TIME_LOG_INTERVAL", 1))

        backup_count = int(
            os.getenv("TIME_LOG_BACKUP_COUNT", 7)
        )

        utc = (
            os.getenv("TIME_LOG_UTC", "False").lower() == "true"
        )

        time_handler = TimedRotatingFileHandler(
            filename=os.path.join(log_directory, time_filename),
            when=when,
            interval=interval,
            backupCount=backup_count,
            encoding="utf-8",
            utc=utc
        )

        time_handler.setFormatter(formatter)
        logger.addHandler(time_handler)

    return logger
