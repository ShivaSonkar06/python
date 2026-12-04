"""Custom module: saves logs and outputs of toolkit operations into text files."""

import datetime
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LOG_DIR = os.path.join(BASE_DIR, "logs")
LOG_FILE = os.path.join(LOG_DIR, "toolkit_log.txt")


def log_event(category, message):
    """Append a time-stamped line to logs/toolkit_log.txt."""
    os.makedirs(LOG_DIR, exist_ok=True)
    stamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(LOG_FILE, "a", encoding="utf-8") as f:
        f.write("[%s] [%s] %s\n" % (stamp, category, message))


def read_log():
    if not os.path.exists(LOG_FILE):
        return ""
    with open(LOG_FILE, "r", encoding="utf-8") as f:
        return f.read()


if __name__ == "__main__":
    log_event("TEST", "Logger works")
    print(read_log())
