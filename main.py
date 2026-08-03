"""
------------------------------------------------------------
Project : RTSP Reader
Author  : Pathan Mohammed Akram Khan

Description:
Main Entry Point
------------------------------------------------------------
"""

import logging

from logger_config import setup_logger

from utils import (

    print_banner,

    create_directories

)

from rtsp_reader import RTSPReader

from exceptions.custom_exceptions import (

    RTSPReaderError

)


def main():

    """
    Main Function
    """

    try:

        # Create Required Folders

        create_directories()

        # Configure Logger

        setup_logger()

        logging.info(

            "Application Started."

        )

        # Banner

        print_banner()

        # Create Reader

        reader = RTSPReader()

        # Run Application

        reader.run()

        logging.info(

            "Application Finished Successfully."

        )

    except RTSPReaderError as error:

        logging.exception(error)

        print()

        print(error)

    except KeyboardInterrupt:

        logging.warning(

            "Application Interrupted by User."

        )

    except Exception as error:

        logging.exception(error)

        print()

        print("Unexpected Error")

        print(error)

    finally:

        logging.info(

            "Application Closed."

        )


if __name__ == "__main__":

    main()