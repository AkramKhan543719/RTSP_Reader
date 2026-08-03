"""
base_reader.py

Abstract Base Class for all Video Readers
"""

from abc import ABC, abstractmethod


class BaseReader(ABC):
    """
    Abstract Base Reader
    """

    @abstractmethod
    def connect(self):
        """
        Connect to Video Source
        """
        pass

    @abstractmethod
    def disconnect(self):
        """
        Disconnect Video Source
        """
        pass

    @abstractmethod
    def read_frame(self):
        """
        Read Single Frame
        """
        pass

    @abstractmethod
    def calculate_fps(self):
        """
        Calculate FPS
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
        Release Resources
        """
        pass

    @abstractmethod
    def run(self):
        """
        Main Execution Loop
        """
        pass