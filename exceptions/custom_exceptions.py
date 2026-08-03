"""
------------------------------------------------------------
Project : RTSP Reader
Author  : Pathan Mohammed Akram Khan

Description:
Custom Exceptions for RTSP Reader
------------------------------------------------------------
"""


class RTSPConnectionError(Exception):
    """Raised when RTSP connection fails."""

    def __init__(self, message="Unable to connect to RTSP stream"):
        super().__init__(message)


class FrameReadError(Exception):
    """Raised when a video frame cannot be read."""

    def __init__(self, message="Unable to read frame"):
        super().__init__(message)


class SnapshotError(Exception):
    """Raised when snapshot saving fails."""

    def __init__(self, message="Unable to save snapshot"):
        super().__init__(message)
        