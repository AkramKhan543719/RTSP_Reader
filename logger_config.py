"""
logger_config.py

Production Logger Configuration
"""

import logging
from logging.handlers import RotatingFileHandler

from config import LOG_FILE


def setup_logger():

    """
    Configure Logger
    """

    logger = logging.getLogger()

    logger.setLevel(logging.INFO)

    if logger.hasHandlers():

        logger.handlers.clear()

    formatter = logging.Formatter(

        "%(asctime)s | %(levelname)-8s | %(message)s",

        datefmt="%Y-%m-%d %H:%M:%S"

    )

    # Console Logger

    console_handler = logging.StreamHandler()

    console_handler.setFormatter(formatter)

    logger.addHandler(console_handler)

    # File Logger

    file_handler = RotatingFileHandler(

        LOG_FILE,

        maxBytes=5 * 1024 * 1024,

        backupCount=5,

        encoding="utf-8"

    )

    file_handler.setFormatter(formatter)

    logger.addHandler(file_handler)

    logging.info("=" * 60)

    logging.info("RTSP Reader Started")

    logging.info("=" * 60)