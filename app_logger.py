import logging
import os

def app_logger():

    log_file = "app_events.log"

    # Check if file exists, if not, create an empty one
    if not os.path.exists(log_file):
        open(log_file, 'w').close()

    app_logger = logging.getLogger(__name__)
    app_logger.setLevel(logging.DEBUG)

    #console handler
    console_handler = logging.StreamHandler()
    console_handler.setLevel(logging.INFO)
    console_format = logging.Formatter('%(name)s ::: %(asctime)s - %(levelname)s - %(message)s')
    console_handler.setFormatter(console_format)

    #file handler
    file_handler = logging.FileHandler(log_file)
    file_handler.setLevel(logging.DEBUG) 
    file_format = logging.Formatter('%(name)s ::: %(asctime)s - %(levelname)s - %(message)s')
    file_handler.setFormatter(file_format)

    #add handlers
    app_logger.addHandler(console_handler)
    app_logger.addHandler(file_handler)

    return app_logger
