import logging
import os

def setup_logging():
    # Ensure logs directory exists if we decide to change the log path, but here we just use bot_activity.log
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s",
        handlers=[
            logging.FileHandler("bot_activity.log"),
            logging.StreamHandler()
        ]
    )
    return logging.getLogger(__name__)
