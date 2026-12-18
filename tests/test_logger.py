import logging

import pytest

from recipecli.logger import setup_logging


@pytest.mark.parametrize("verbose, expected_level", [
    (True, logging.DEBUG),
    (False, logging.INFO),
])
def test_setup_logging_sets_console_level_by_verbose_flag(tmp_path, verbose, expected_level) -> None:
    logger = setup_logging(tmp_path / "app.log", verbose)
    try:
        console = [h for h in logger.handlers if not isinstance(h, logging.FileHandler)][0]
        assert console.level == expected_level
    finally:
        for handler in list(logger.handlers):
            handler.close()
            logger.removeHandler(handler)


def test_setup_logging_creates_log_file(tmp_path) -> None:
    log_file = tmp_path / "logs" / "app.log"
    logger = setup_logging(log_file)
    try:
        logger.info("test")
        assert log_file.exists()
    finally:
        for handler in list(logger.handlers):
            handler.close()
            logger.removeHandler(handler)