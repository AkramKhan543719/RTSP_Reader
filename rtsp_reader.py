"""
------------------------------------------------------------
Project : RTSP Reader
Author  : Pathan Mohammed Akram Khan

Description:
Production Ready RTSP Reader
------------------------------------------------------------
"""

import os
import cv2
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
    FPS,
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

        self.connected = False

        self.retry_count = 0

        self.frame = None

        self.statistics = Statistics()

        self.frame_counter = 0

        self.current_fps = 0.0

        self.start_time = time.time()

        self.fps_timer = time.time()

        logging.info("RTSP Reader Initialized")

    # ==========================================================
    # CONNECT
    # ==========================================================

    def connect(self):

        try:

            if not RTSP_URL.strip():

                raise InvalidRTSPURLError(
                    "RTSP URL cannot be empty."
                )

            logging.info(
                f"Connecting to {RTSP_URL}"
            )

            os.environ[
                "OPENCV_FFMPEG_CAPTURE_OPTIONS"
            ] = "rtsp_transport;tcp"

            self.capture = cv2.VideoCapture(
                RTSP_URL,
                cv2.CAP_FFMPEG
            )

            if not self.capture.isOpened():

                raise CameraConnectionError(
                    "Unable to connect to RTSP Stream."
                )

            self.capture.set(
                cv2.CAP_PROP_BUFFERSIZE,
                1
            )

            self.capture.set(
                cv2.CAP_PROP_FRAME_WIDTH,
                FRAME_WIDTH
            )

            self.capture.set(
                cv2.CAP_PROP_FRAME_HEIGHT,
                FRAME_HEIGHT
            )

            self.capture.set(
                cv2.CAP_PROP_FPS,
                FPS
            )

            self.connected = True

            self.retry_count = 0

            logging.info(
                "RTSP Connection Successful."
            )

            logging.info(
                f"Resolution : {FRAME_WIDTH}x{FRAME_HEIGHT}"
            )

            logging.info(
                f"FPS : {FPS}"
            )

        except Exception as error:

            logging.exception(error)

            raise CameraConnectionError(
                str(error)
            )

    # ==========================================================
    # DISCONNECT
    # ==========================================================

    def disconnect(self):

        if self.capture is not None:

            self.capture.release()

            self.capture = None

        self.connected = False

        logging.info(
            "Camera Disconnected."
        )

    # ==========================================================
    # READ FRAME
    # ==========================================================

    def read_frame(self):
        """
        Read Latest Frame from RTSP Stream
        """

        if self.capture is None:

            raise CameraDisconnectedError(
                "Camera is not connected."
            )

        if not self.capture.isOpened():

            raise CameraDisconnectedError(
                "Camera connection lost."
            )

        # Drop old buffered frames to reduce latency
        for _ in range(2):

            self.capture.grab()

        success, frame = self.capture.read()

        if not success:

            self.statistics.increment_failed_frames()

            raise FrameReadError(
                "Unable to read frame."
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

        elapsed = time.time() - self.fps_timer

        if elapsed >= 1.0:

            self.current_fps = self.frame_counter / elapsed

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
        Display Frame
        """

        if SHOW_FPS:

            cv2.putText(

                frame,

                f"FPS : {self.current_fps:.2f}",

                (20, 40),

                cv2.FONT_HERSHEY_SIMPLEX,

                0.8,

                (0, 255, 0),

                2

            )

        timestamp = datetime.now().strftime(
            "%Y-%m-%d %H:%M:%S"
        )

        cv2.putText(

            frame,

            timestamp,

            (20, 75),

            cv2.FONT_HERSHEY_SIMPLEX,

            0.6,

            (255, 255, 255),

            2

        )

        cv2.putText(

            frame,

            "Status : Connected",

            (20, 105),

            cv2.FONT_HERSHEY_SIMPLEX,

            0.6,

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

            if frame is None:

                raise SnapshotError(
                    "Frame is Empty."
                )

            filename = snapshot_filename()

            filepath = os.path.abspath(
                os.path.join(
                    SNAPSHOT_FOLDER,
                    filename
                )
            )

            print("Saving to:", filepath)

            success = cv2.imwrite(
                filepath,
                frame
            )

            print("Saved:", success)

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

            raise SnapshotError(
                str(error)
            )

    # ==========================================================
    # RECONNECT
    # ==========================================================

    def reconnect(self):
        """
        Reconnect RTSP Stream
        """

        logging.warning(
            "Camera Connection Lost."
        )

        self.statistics.increment_reconnections()

        self.disconnect()

        for attempt in range(
            1,
            MAX_RECONNECT_ATTEMPTS + 1
        ):

            try:

                logging.info(
                    f"Reconnect Attempt {attempt}/{MAX_RECONNECT_ATTEMPTS}"
                )

                time.sleep(
                    RECONNECT_DELAY
                )

                self.connect()

                logging.info(
                    "Camera Reconnected Successfully."
                )

                return

            except Exception as error:

                logging.error(
                    f"Reconnect Failed : {error}"
                )

        raise ReconnectionError(
            "Maximum Reconnection Attempts Reached."
        )
    
    # ==========================================================
    # CLEANUP
    # ==========================================================

    def cleanup(self):
        """
        Release Resources
        """

        logging.info(
            "Cleaning Resources..."
        )

        self.disconnect()

        cv2.destroyAllWindows()

        runtime = format_runtime(

            time.time() - self.start_time

        )

        self.statistics.set_runtime(
            runtime
        )

        logging.info(
            "Application Closed Successfully."
        )

        self.statistics.display()

    # ==========================================================
    # RUN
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

                    if frame is None:

                        continue

                    self.calculate_fps()

                    self.display_frame(frame)

                    # Simplified keyboard handling with 30ms delay
                    key = cv2.waitKey(30) & 0xFF

                    # Snapshot
                    if key == ord('s'):

                        logging.info("Snapshot Key Pressed")

                        self.capture_snapshot(frame)

                    # Quit
                    elif key == ord('q'):

                        logging.info("Quit Key Pressed")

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