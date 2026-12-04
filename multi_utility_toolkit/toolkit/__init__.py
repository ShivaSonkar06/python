"""
Multi-Utility Toolkit package.

Importing this package initialises it and exposes every utility module:

    datetime_utils  - date/time operations (datetime + time modules)
    math_utils      - arithmetic, trigonometry, logarithms, geometry (math module)
    random_utils    - random numbers, lists, passwords, OTPs, games (random module)
    uuid_utils      - unique identifiers (uuid module)
    file_ops        - custom module: create / write / read / append files
    unit_tools      - custom module: unit conversions
    explorer        - dynamic module exploration using dir()
    logger_utils    - custom module: saves logs to text files
"""

__version__ = "1.0.0"

from . import (  # noqa: E402,F401
    datetime_utils,
    math_utils,
    random_utils,
    uuid_utils,
    file_ops,
    unit_tools,
    explorer,
    logger_utils,
)

__all__ = [
    "datetime_utils",
    "math_utils",
    "random_utils",
    "uuid_utils",
    "file_ops",
    "unit_tools",
    "explorer",
    "logger_utils",
]
