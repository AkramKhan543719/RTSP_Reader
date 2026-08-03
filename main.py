"""
------------------------------------------------------------
Project : RTSP Reader
Author  : Pathan Mohammed Akram Khan

Description:
Main Entry Point
------------------------------------------------------------
"""

from rtsp_reader import RTSPReader
from logger_config import logger


def main():

    logger.info("=" * 60)
    logger.info("RTSP Reader Started")
    logger.info("=" * 60)

    try:

        reader = RTSPReader()

        reader.connect()

        reader.read_stream()

    except Exception as error:

        logger.error(f"Application Error : {error}")

    finally:

        logger.info("Application Terminated")


if __name__ == "__main__":

    main()