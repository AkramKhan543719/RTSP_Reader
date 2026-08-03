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
import logging

from datetime import datetime

from base_reader import BaseReader

from statistics import Statistics

from utils import (
    snapshot_filename,
    format_runtime
)

from config import (
    RTSP_URL,
    WINDOW_NAME,
    FRAME_WIDTH,
    FRAME_HEIGHT,
    DISPLAY_WINDOW,
    SHOW_FPS,
    SNAPSHOT_FOLDER,
    SNAPSHOT_KEY,
    QUIT_KEY,
    MAX_RECONNECT_ATTEMPTS,
    RECONNECT_DELAY
)

from exceptions.custom_exceptions import (

    InvalidRTSPURLError,

    CameraConnectionError,

    CameraDisconnectedError,

    FrameReadError,

    SnapshotError,

    ReconnectionError

)


class RTSPReader(BaseReader):

    """
    Production Ready RTSP Reader
    """

    def __init__(self):

        self.capture = None

        self.statistics = Statistics()

        self.connected = False

        self.retry_count = 0

        self.start_time = time.time()

        self.fps_timer = time.time()

        self.frame_counter = 0

        self.current_fps = 0.0

        self.frame = None

        logging.info("RTSP Reader Initialized")

    # ==========================================================
    # CONNECT
    # ==========================================================

    def connect(self):
        """
        Connect to RTSP Stream
        """

        if not RTSP_URL.strip():

            logging.error("RTSP URL is Empty.")

            raise InvalidRTSPURLError(
                "RTSP URL cannot be empty."
            )

        logging.info(
            "Connecting to RTSP Stream..."
        )

        self.capture = cv2.VideoCapture(RTSP_URL)

        if not self.capture.isOpened():

            logging.error(
                "Unable to Connect to Camera."
            )

            raise CameraConnectionError(
                "Unable to connect to RTSP Camera."
            )

        self.capture.set(
            cv2.CAP_PROP_FRAME_WIDTH,
            FRAME_WIDTH
        )

        self.capture.set(
            cv2.CAP_PROP_FRAME_HEIGHT,
            FRAME_HEIGHT
        )

        self.connected = True

        self.retry_count = 0

        logging.info(
            "Camera Connected Successfully."
        )

    # ==========================================================
    # DISCONNECT
    # ==========================================================

    def disconnect(self):
        """
        Disconnect Camera
        """

        if self.capture is not None:

            self.capture.release()

            self.capture = None

        self.connected = False

        logging.info(
            "Camera Disconnected Successfully."
        )
    # ==========================================================
    # READ FRAME
    # ==========================================================

    def read_frame(self):
        """
        Read Single Frame
        """

        if self.capture is None:

            logging.error(
                "Camera is not Connected."
            )

            raise CameraDisconnectedError(
                "Camera is not Connected."
            )

        if not self.capture.isOpened():

            logging.warning(
                "Camera Connection Lost."
            )

            raise CameraDisconnectedError(
                "Camera Connection Lost."
            )

        success, frame = self.capture.read()

        if not success:

            self.statistics.increment_failed_frames()

            logging.error(
                "Unable to Read Frame."
            )

            raise FrameReadError(
                "Frame Read Failed."
            )

        self.frame = frame

        self.frame_counter += 1

        self.statistics.increment_frames()

        return frame
    # ==========================================================
    # CALCULATE FPS
    # ==========================================================

    def calculate_fps(self):
        """
        Calculate Stable FPS
        """

        elapsed_time = time.time() - self.fps_timer

        if elapsed_time >= 1.0:

            self.current_fps = (

                self.frame_counter / elapsed_time

            )

            self.statistics.set_fps(

                self.current_fps

            )

            self.frame_counter = 0

            self.fps_timer = time.time()

        return self.current_fps

    # ==========================================================
    # DISPLAY FRAME
    # ==========================================================

    def display_frame(self, frame):
        """
        Display Video Frame
        """

        if SHOW_FPS:

            cv2.putText(

                frame,

                f"FPS : {self.current_fps:.2f}",

                (20, 40),

                cv2.FONT_HERSHEY_SIMPLEX,

                1,

                (0, 255, 0),

                2

            )

        timestamp = datetime.now().strftime(

            "%Y-%m-%d %H:%M:%S"

        )

        cv2.putText(

            frame,

            timestamp,

            (20, 80),

            cv2.FONT_HERSHEY_SIMPLEX,

            0.7,

            (255, 255, 255),

            2

        )

        cv2.putText(

            frame,

            "Status : Connected",

            (20, 120),

            cv2.FONT_HERSHEY_SIMPLEX,

            0.7,

            (0, 255, 0),

            2

        )

        if DISPLAY_WINDOW:

            cv2.imshow(

                WINDOW_NAME,

                frame

            )
    # ==========================================================
    # CAPTURE SNAPSHOT
    # ==========================================================

    def capture_snapshot(self, frame):
        """
        Save Snapshot
        """

        try:

            filename = snapshot_filename()

            filepath = os.path.join(

                SNAPSHOT_FOLDER,

                filename

            )

            success = cv2.imwrite(

                filepath,

                frame

            )

            if not success:

                raise SnapshotError(
                    "Unable to Save Snapshot."
                )

            self.statistics.increment_snapshots()

            logging.info(

                f"Snapshot Saved : {filepath}"

            )

        except Exception as error:

            logging.exception(error)

            raise SnapshotError(str(error))

    # ==========================================================
    # RECONNECT
    # ==========================================================

    def reconnect(self):
        """
        Reconnect Camera
        """

        logging.warning(
            "Camera Disconnected."
        )

        self.statistics.increment_reconnections()

        self.disconnect()

        for attempt in range(

            1,

            MAX_RECONNECT_ATTEMPTS + 1

        ):

            try:

                logging.info(

                    f"Reconnect Attempt : {attempt}"

                )

                time.sleep(

                    RECONNECT_DELAY

                )

                self.connect()

                logging.info(

                    "Reconnected Successfully."

                )

                return

            except Exception as error:

                logging.error(error)

        raise ReconnectionError(

            "Maximum Reconnection Attempts Exceeded."

        )

    # ==========================================================
    # CLEANUP
    # ==========================================================

    def cleanup(self):
        """
        Release Resources
        """

        logging.info("Cleaning Resources...")

        self.disconnect()

        cv2.destroyAllWindows()

        runtime = format_runtime(

            time.time() - self.start_time

        )

        self.statistics.set_runtime(runtime)

        logging.info("Application Closed Successfully.")

        self.statistics.display()

    # ==========================================================
    # RUN APPLICATION
    # ==========================================================

    def run(self):
        """
        Main Execution Loop
        """

        try:

            self.connect()

            while True:

                try:

                    frame = self.read_frame()

                    self.calculate_fps()

                    self.display_frame(frame)

                    key = cv2.waitKey(1) & 0xFF

                    if key == SNAPSHOT_KEY:

                        self.capture_snapshot(frame)

                    elif key == QUIT_KEY:

                        logging.info(

                            "Quit Key Pressed."

                        )

                        break

                except (

                    CameraDisconnectedError,

                    FrameReadError

                ) as error:

                    logging.warning(error)

                    self.reconnect()

                except Exception as error:

                    logging.exception(error)

                    break

        except Exception as error:

            logging.exception(error)

        finally:

            self.cleanup()