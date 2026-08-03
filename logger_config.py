"""
------------------------------------------------------------
Project : RTSP Reader
Author  : Pathan Mohammed Akram Khan

Description:
Logger configuration for RTSP Reader.
------------------------------------------------------------
"""

import logging
import os
from config import LOG_FILE


def setup_logger():

    logger = logging.getLogger("RTSPReader")

    logger.setLevel(logging.INFO)

    if logger.hasHandlers():
        logger.handlers.clear()

    formatter = logging.Formatter(
        "%(asctime)s | %(levelname)s | %(message)s"
    )

    file_handler = logging.FileHandler(LOG_FILE)
    file_handler.setFormatter(formatter)

    console_handler = logging.StreamHandler()
    console_handler.setFormatter(formatter)

    logger.addHandler(file_handler)
    logger.addHandler(console_handler)

    return logger


logger = setup_logger()