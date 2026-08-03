"""
------------------------------------------------------------
Project : RTSP Reader
Author  : Pathan Mohammed Akram Khan

Description:
Production Ready RTSP Reader
------------------------------------------------------------
"""

import cv2
import os
import time
from datetime import datetime

from base_reader import BaseReader
from logger_config import logger
from config import (
    RTSP_URL,
    MAX_RETRIES,
    RECONNECT_DELAY,
    SNAPSHOT_FOLDER,
    WINDOW_NAME
)

from exceptions.custom_exceptions import (
    RTSPConnectionError,
    FrameReadError,
    SnapshotError
)


class RTSPReader(BaseReader):

    def __init__(self):

        self.url = RTSP_URL
        self.capture = None
        self.retry_count = 0

    # ==========================================================
    # Connect
    # ==========================================================

    def connect(self):

        logger.info("Connecting to RTSP Stream...")

        self.capture = cv2.VideoCapture(self.url)

        if not self.capture.isOpened():
            raise RTSPConnectionError()

        logger.info("Connected Successfully.")

    # ==========================================================
    # Read Stream
    # ==========================================================

    def read_stream(self):

        previous_time = 0

        while True:

            success, frame = self.capture.read()

            if not success:

                logger.warning("Frame Read Failed.")

                self.reconnect()

                continue

            # ---------------- FPS ----------------

            current_time = time.time()

            fps = 1 / (current_time - previous_time) if previous_time else 0

            previous_time = current_time

            cv2.putText(
                frame,
                f"FPS : {int(fps)}",
                (20, 35),
                cv2.FONT_HERSHEY_SIMPLEX,
                1,
                (0, 255, 0),
                2
            )

            cv2.imshow(WINDOW_NAME, frame)

            key = cv2.waitKey(1) & 0xFF

            # Quit

            if key == ord("q"):

                logger.info("Application Closed.")

                break

            # Snapshot

            elif key == ord("s"):

                self.capture_snapshot(frame)

        self.release()

    # ==========================================================
    # Reconnect
    # ==========================================================

    def reconnect(self):

        self.retry_count += 1

        if self.retry_count > MAX_RETRIES:

            raise RTSPConnectionError(
                "Maximum Reconnection Attempts Reached."
            )

        logger.info(
            f"Reconnect Attempt : {self.retry_count}"
        )

        time.sleep(RECONNECT_DELAY)

        self.capture.release()

        self.connect()

    # ==========================================================
    # Snapshot
    # ==========================================================

    def capture_snapshot(self, frame):

        try:

            filename = datetime.now().strftime(
                "%Y%m%d_%H%M%S.jpg"
            )

            filepath = os.path.join(
                SNAPSHOT_FOLDER,
                filename
            )

            cv2.imwrite(filepath, frame)

            logger.info(
                f"Snapshot Saved : {filepath}"
            )

        except Exception as e:

            raise SnapshotError(str(e))

    # ==========================================================
    # Release
    # ==========================================================

    def release(self):

        if self.capture is not None:

            self.capture.release()

        cv2.destroyAllWindows()

        logger.info("Resources Released.")