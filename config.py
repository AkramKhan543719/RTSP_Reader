"""
------------------------------------------------------------
Project : RTSP Reader
Author  : Pathan Mohammed Akram Khan
Description:
Configuration file for RTSP Reader application.
------------------------------------------------------------
"""

import os

# ============================================================
# RTSP Configuration
# ============================================================

# Trainer will provide the RTSP URL.
RTSP_URL = ""

# ============================================================
# Reconnection Settings
# ============================================================

MAX_RETRIES = 5
RECONNECT_DELAY = 5  # seconds

# ============================================================
# Snapshot Configuration
# ============================================================

SNAPSHOT_FOLDER = "snapshots"

# ============================================================
# Logging Configuration
# ============================================================

LOG_FOLDER = "logs"
LOG_FILE = os.path.join(LOG_FOLDER, "rtsp_reader.log")

# ============================================================
# Display Settings
# ============================================================

WINDOW_NAME = "RTSP Live Stream"

# ============================================================
# Create Required Directories
# ============================================================

os.makedirs(LOG_FOLDER, exist_ok=True)
os.makedirs(SNAPSHOT_FOLDER, exist_ok=True)