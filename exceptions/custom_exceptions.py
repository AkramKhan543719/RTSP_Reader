"""
------------------------------------------------------------
Project : RTSP Reader
Author  : Pathan Mohammed Akram Khan

Description:
Custom Exceptions
------------------------------------------------------------
"""


class RTSPReaderError(Exception):
    """
    Base Exception for RTSP Reader
    """
    pass


# ==========================================================
# Invalid RTSP URL
# ==========================================================

class InvalidRTSPURLError(RTSPReaderError):

    def __init__(
        self,
        message="Invalid RTSP URL."
    ):

        super().__init__(message)


# ==========================================================
# Camera Connection Error
# ==========================================================

class CameraConnectionError(RTSPReaderError):

    def __init__(
        self,
        message="Unable to Connect to Camera."
    ):

        super().__init__(message)


# ==========================================================
# Camera Disconnected
# ==========================================================

class CameraDisconnectedError(RTSPReaderError):

    def __init__(
        self,
        message="Camera Disconnected."
    ):

        super().__init__(message)


# ==========================================================
# Frame Read Error
# ==========================================================

class FrameReadError(RTSPReaderError):

    def __init__(
        self,
        message="Unable to Read Frame."
    ):

        super().__init__(message)


# ==========================================================
# Snapshot Error
# ==========================================================

class SnapshotError(RTSPReaderError):

    def __init__(
        self,
        message="Unable to Save Snapshot."
    ):

        super().__init__(message)


# ==========================================================
# Reconnection Error
# ==========================================================

class ReconnectionError(RTSPReaderError):

    def __init__(
        self,
        message="Maximum Reconnection Attempts Exceeded."
    ):

        super().__init__(message)