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
    """

    @abstractmethod
    def connect(self):
        """
        Connect to Camera
        """
        pass

    @abstractmethod
    def disconnect(self):
        """
        Disconnect Camera
        """
        pass

    @abstractmethod
    def read_frame(self):
        """
        Read Frame
        """
        pass

    @abstractmethod
    def calculate_fps(self):
        """
        Calculate FPS
        """
        pass

    @abstractmethod
    def display_frame(self, frame):
        """
        Display Frame
        """
        pass

    @abstractmethod
    def capture_snapshot(self, frame):
        """
        Save Snapshot
        """
        pass

    @abstractmethod
    def reconnect(self):
        """
        Reconnect Camera
        """
        pass

    @abstractmethod
    def cleanup(self):
        """
        Cleanup Resources
        """
        pass

    @abstractmethod
    def run(self):
        """
        Run Application
        """
        pass