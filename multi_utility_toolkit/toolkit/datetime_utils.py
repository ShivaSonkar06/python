"""Date and time utilities built on the standard `datetime` and `time` modules."""

import datetime
import time

DATE_FORMAT = "%Y-%m-%d"
DATETIME_FORMAT = "%Y-%m-%d %H:%M:%S"


def current_datetime(fmt=DATETIME_FORMAT):
    """Return the current date and time as a user-friendly string."""
    return datetime.datetime.now().strftime(fmt)


def parse_date(text, fmt=DATE_FORMAT):
    """Convert text such as '2025-01-04' into a datetime object."""
    try:
        return datetime.datetime.strptime(text.strip(), fmt)
    except ValueError:
        raise ValueError("Invalid date '%s'. Please use the format YYYY-MM-DD." % text)


def date_difference(first, second):
    """Return the number of days between two YYYY-MM-DD dates (always positive)."""
    return abs((parse_date(second) - parse_date(first)).days)


def format_date(date_text, fmt):
    """Format a YYYY-MM-DD date using a custom strftime format."""
    return parse_date(date_text).strftime(fmt)


def working_hours(start, end):
    """
    Calculate working hours between two 24h times ('HH:MM') using the time module.
    If the end time is earlier than the start time, a shift past midnight is assumed.
    """
    try:
        s = time.strptime(start.strip(), "%H:%M")
        e = time.strptime(end.strip(), "%H:%M")
    except ValueError:
        raise ValueError("Invalid time. Please use the 24-hour format HH:MM.")
    minutes = (e.tm_hour * 60 + e.tm_min) - (s.tm_hour * 60 + s.tm_min)
    if minutes < 0:
        minutes += 24 * 60
    return minutes / 60.0


class Stopwatch:
    """A simple stopwatch based on time.perf_counter()."""

    def __init__(self):
        self._start = None
        self._elapsed = 0.0

    def start(self):
        self._start = time.perf_counter()

    def stop(self):
        if self._start is None:
            raise RuntimeError("Stopwatch has not been started.")
        self._elapsed = time.perf_counter() - self._start
        self._start = None
        return self._elapsed


def countdown(seconds, display=print, sleep=time.sleep):
    """Count down from `seconds` to zero, calling display() every second."""
    if seconds <= 0:
        raise ValueError("Countdown time must be greater than zero.")
    for remaining in range(int(seconds), 0, -1):
        mins, secs = divmod(remaining, 60)
        display("Time left: %02d:%02d" % (mins, secs))
        sleep(1)
    display("Time's up!")


if __name__ == "__main__":
    print("Now:", current_datetime())
    print("Difference:", date_difference("2024-12-25", "2025-01-04"), "days")
    print("Formatted:", format_date("2025-01-04", "%d %B %Y"))
    print("Working hours:", working_hours("09:00", "17:30"))
