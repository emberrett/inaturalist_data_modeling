import logging
import sys


LOG_FORMAT = "%(asctime)s %(levelname)s %(name)s %(message)s"


def configure_logging(level: int = logging.INFO) -> None:
    """Configure project-wide logging to stdout."""
    logging.basicConfig(level=level, stream=sys.stdout, format=LOG_FORMAT)
