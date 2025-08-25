import logging
import os

class LogGen:
    @staticmethod
    def loggen():
        os.makedirs("Logs", exist_ok=True)
        logging.basicConfig(
            filename=os.path.join("Logs", "automation.log"),
            format="%(asctime)s | %(levelname)s | %(filename)s:%(lineno)d | %(message)s",
            datefmt="%Y-%m-%d %H:%M:%S",
            level=logging.INFO
        )
        logger = logging.getLogger()
        if not logger.handlers:
            # basicConfig already added a handler for root; ensure level
            logger.setLevel(logging.INFO)
        return logger
