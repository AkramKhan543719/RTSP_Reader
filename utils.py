"""
------------------------------------------------------------
Project : RTSP Reader
Author  : Pathan Mohammed Akram Khan

Description:
Utility Functions
------------------------------------------------------------
"""

import os
from datetime import datetime

from config import (
    LOG_FOLDER,
    REPORT_FOLDER,
    SNAPSHOT_FOLDER,
    PROJECT_NAME,
    VERSION
)


# ==========================================================
# CREATE DIRECTORIES
# ==========================================================

def create_directories():
    """
    Create Required Project Directories
    """

    directories = [

        LOG_FOLDER,

        REPORT_FOLDER,

        SNAPSHOT_FOLDER

    ]

    for directory in directories:

        os.makedirs(

            directory,

            exist_ok=True

        )


# ==========================================================
# SNAPSHOT FILE NAME
# ==========================================================

def snapshot_filename():
    """
    Generate Snapshot File Name
    """

    return datetime.now().strftime(
        "snapshot_%Y%m%d_%H%M%S.jpg"
    )


# ==========================================================
# FORMAT RUNTIME
# ==========================================================

def format_runtime(seconds):
    """
    Convert Seconds into HH:MM:SS
    """

    hours = int(seconds // 3600)

    minutes = int(
        (seconds % 3600) // 60
    )

    secs = int(seconds % 60)

    return f"{hours:02}:{minutes:02}:{secs:02}"


# ==========================================================
# PROJECT BANNER
# ==========================================================

def print_banner():
    """
    Display Project Banner
    """

    print()

    print("=" * 60)

    print(PROJECT_NAME.center(60))

    print("=" * 60)

    print(f"Version : {VERSION}")

    print()

    print("Production Ready RTSP Reader")

    print("Developed using Python + OpenCV")

    print("=" * 60)

    print()