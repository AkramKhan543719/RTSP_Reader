"""
------------------------------------------------------------
Project : RTSP Reader
Author  : Pathan Mohammed Akram Khan

Description:
Abstract Base Class for RTSP Reader
------------------------------------------------------------
"""

from abc import ABC, abstractmethod


class BaseReader(ABC):
    """
    Abstract Base Class

    Any class inheriting BaseReader
    must implement all abstract methods.
    """

    @abstractmethod
    def connect(self):
        """Connect to RTSP Stream"""
        pass

    @abstractmethod
    def read_stream(self):
        """Read Video Stream"""
        pass

    @abstractmethod
    def reconnect(self):
        """Reconnect if connection is lost"""
        pass

    @abstractmethod
    def capture_snapshot(self, frame):
        """Capture Snapshot"""
        pass

    @abstractmethod
    def release(self):
        """Release Camera Resources"""
        pass