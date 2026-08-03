"""
utils.py

Utility functions for RTSP Reader
"""

import os
from datetime import datetime


def create_directories():
    """
    Create required folders
    """

    directories = [

        "logs",

        "reports",

        "snapshots"

    ]

    for directory in directories:

        os.makedirs(directory, exist_ok=True)


def print_banner():
    """
    Display Project Banner
    """

    print("=" * 60)
    print("                    RTSP READER")
    print("=" * 60)
    print("Developer : Pathan Mohammed Akram Khan")
    print("Version   : 2.0")
    print("=" * 60)


def current_time():

    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


def snapshot_filename():

    return datetime.now().strftime(
        "snapshot_%Y%m%d_%H%M%S.jpg"
    )


def format_runtime(seconds):

    hours = int(seconds // 3600)

    minutes = int((seconds % 3600) // 60)

    seconds = int(seconds % 60)

    return f"{hours:02}:{minutes:02}:{seconds:02}"