"""
custom_exceptions.py

Custom Exception Classes
"""


class RTSPReaderError(Exception):
    """
    Base Exception for RTSP Reader
    """

    def __init__(self, message="RTSP Reader Error"):

        super().__init__(message)


class InvalidRTSPURLError(RTSPReaderError):
    """
    Invalid RTSP URL
    """

    def __init__(self, message="Invalid RTSP URL"):

        super().__init__(message)


class CameraConnectionError(RTSPReaderError):
    """
    Camera Connection Failed
    """

    def __init__(self, message="Unable to connect to camera"):

        super().__init__(message)


class CameraDisconnectedError(RTSPReaderError):
    """
    Camera Disconnected
    """

    def __init__(self, message="Camera disconnected"):

        super().__init__(message)


class FrameReadError(RTSPReaderError):
    """
    Unable to read frame
    """

    def __init__(self, message="Unable to read frame"):

        super().__init__(message)


class SnapshotError(RTSPReaderError):
    """
    Snapshot Saving Failed
    """

    def __init__(self, message="Snapshot could not be saved"):

        super().__init__(message)


class ReconnectionError(RTSPReaderError):
    """
    Reconnection Failed
    """

    def __init__(self, message="Maximum reconnection attempts exceeded"):

        super().__init__(message)