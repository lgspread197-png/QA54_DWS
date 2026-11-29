
import logging
from pathlib import Path

#  путь к папке с логами
LOG_FILE = Path(__file__).resolve().parent.parent / "tests" / "test.log"


def setup_logging():
    # настраиваем корневой логгер
    root_logger = logging.getLogger()
    root_logger.setLevel(logging.INFO)

    # формат сообщений
    formatter = logging.Formatter(
        "%(asctime)s - %(name)s - %(levelname)s - %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S"
    )

    # предотвращаем повторное добавление обработчиков
    if any(getattr(handler, "_dws_handler", False)
           for handler in root_logger.handlers):
        return

    #  вывод логов в консоль
    console_handler = logging.StreamHandler()
    console_handler.setFormatter(formatter)
    console_handler._dws_handler = True

    #  запись логов в tests/test.log
    file_handler = logging.FileHandler(LOG_FILE, mode="w", encoding="utf-8")
    file_handler.setFormatter(formatter)
    file_handler._dws_handler = True

    root_logger.addHandler(console_handler)
    root_logger.addHandler(file_handler)
