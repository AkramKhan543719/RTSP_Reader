"""
------------------------------------------------------------
Project : RTSP Reader
Author  : Pathan Mohammed Akram Khan

Description:
Logger Configuration
------------------------------------------------------------
"""

import os
import logging

from config import (
    LOG_FOLDER,
    LOG_FILE,
    LOG_LEVEL
)


def setup_logger():
    """
    Configure Logger
    """

    os.makedirs(
        LOG_FOLDER,
        exist_ok=True
    )

    logger = logging.getLogger()

    # Remove duplicate handlers
    if logger.hasHandlers():

        logger.handlers.clear()

    logger.setLevel(
        getattr(logging, LOG_LEVEL)
    )

    formatter = logging.Formatter(

        "%(asctime)s | %(levelname)-8s | %(message)s",

        datefmt="%Y-%m-%d %H:%M:%S"

    )

    # Console Logger
    console_handler = logging.StreamHandler()

    console_handler.setFormatter(
        formatter
    )

    # File Logger
    file_handler = logging.FileHandler(
        LOG_FILE,
        mode="a"
    )

    file_handler.setFormatter(
        formatter
    )

    logger.addHandler(
        console_handler
    )

    logger.addHandler(
        file_handler
    )

    logging.info("=" * 60)

    logging.info(
        "Logger Initialized Successfully."
    )

    logging.info("=" * 60)