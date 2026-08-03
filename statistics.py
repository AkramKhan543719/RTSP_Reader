"""
statistics.py

Stores runtime statistics
"""


class Statistics:

    def __init__(self):

        self.frames_read = 0

        self.snapshots = 0

        self.reconnections = 0

        self.failed_frames = 0

        self.fps = 0.0

        self.runtime = 0

    def increment_frames(self):

        self.frames_read += 1

    def increment_snapshots(self):

        self.snapshots += 1

    def increment_reconnections(self):

        self.reconnections += 1

    def increment_failed_frames(self):

        self.failed_frames += 1

    def set_fps(self, fps):

        self.fps = fps

    def set_runtime(self, runtime):

        self.runtime = runtime

    def display(self):

        print()

        print("=" * 60)

        print("STATISTICS")

        print("=" * 60)

        print(f"Frames Read     : {self.frames_read}")

        print(f"FPS             : {self.fps:.2f}")

        print(f"Snapshots       : {self.snapshots}")

        print(f"Reconnects      : {self.reconnections}")

        print(f"Failed Frames   : {self.failed_frames}")

        print(f"Runtime         : {self.runtime}")

        print("=" * 60)