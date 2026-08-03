"""
config.py

Configuration File
"""

# ==========================
# RTSP Configuration
# ==========================

# Mentor will provide this URL
RTSP_URL = ""

# Example:
# RTSP_URL = "rtsp://admin:password@192.168.1.100:554/stream"

# ==========================
# Camera Settings
# ==========================

WINDOW_NAME = "RTSP Reader"

SHOW_FPS = True

DISPLAY_WINDOW = True

FRAME_WIDTH = 1280

FRAME_HEIGHT = 720

# ==========================
# Reconnection
# ==========================

MAX_RECONNECT_ATTEMPTS = 5

RECONNECT_DELAY = 5

# ==========================
# Snapshot
# ==========================

SNAPSHOT_FOLDER = "snapshots"

SNAPSHOT_KEY = ord("s")

# ==========================
# Quit Application
# ==========================

QUIT_KEY = ord("q")

# ==========================
# Logging
# ==========================

LOG_FILE = "logs/rtsp_reader.log"

LOG_LEVEL = "INFO"

# ==========================
# Reports
# ==========================

REPORT_FOLDER = "reports"

# ==========================
# FPS
# ==========================

FPS_UPDATE_INTERVAL = 1

# ==========================
# Timeouts
# ==========================

CONNECTION_TIMEOUT = 10