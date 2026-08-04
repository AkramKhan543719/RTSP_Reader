"""
------------------------------------------------------------
Project : RTSP Reader
Author  : Pathan Mohammed Akram Khan

Description:
Runtime Statistics
------------------------------------------------------------
"""


class Statistics:
    """
    Runtime Statistics
    """

    def __init__(self):

        self.total_frames = 0

        self.failed_frames = 0

        self.snapshot_count = 0

        self.reconnection_count = 0

        self.current_fps = 0.0

        self.runtime = "00:00:00"

    # ==========================================================
    # Frames
    # ==========================================================

    def increment_frames(self):

        self.total_frames += 1

    # ==========================================================
    # Failed Frames
    # ==========================================================

    def increment_failed_frames(self):

        self.failed_frames += 1

    # ==========================================================
    # Snapshots
    # ==========================================================

    def increment_snapshots(self):

        self.snapshot_count += 1

    # ==========================================================
    # Reconnections
    # ==========================================================

    def increment_reconnections(self):

        self.reconnection_count += 1

    # ==========================================================
    # FPS
    # ==========================================================

    def set_fps(self, fps):

        self.current_fps = fps

    # ==========================================================
    # Runtime
    # ==========================================================

    def set_runtime(self, runtime):

        self.runtime = runtime

    # ==========================================================
    # Display Statistics
    # ==========================================================

    def display(self):

        print()

        print("=" * 60)

        print("APPLICATION STATISTICS")

        print("=" * 60)

        print(f"Frames Read          : {self.total_frames}")

        print(f"Failed Frames        : {self.failed_frames}")

        print(f"Snapshots Captured   : {self.snapshot_count}")

        print(f"Reconnect Attempts   : {self.reconnection_count}")

        print(f"Current FPS          : {self.current_fps:.2f}")

        print(f"Runtime              : {self.runtime}")

        print("=" * 60)