
import logging
import time

from logger_config import get_logger

# Initialize logger
logger = get_logger("MyApplication")


def perform_calculation():

    a = 10
    b = 0

    logger.debug("Debugging information")

    logger.info("Application started")

    logger.warning("This is a warning message")

    try:
        c = a / b

        logger.info("Calculation completed: %s", c)

    except ZeroDivisionError:
        logger.exception("Division by zero error occurred")

    logger.info("Application finished")


if __name__ == "__main__":

    logger.info("Logging test started")

    for i in range(100):

        logger.info(
            "Testing log rotation - Record number %s", i
        )

        perform_calculation()

        time.sleep(1)

    logger.info("Logging test completed")
