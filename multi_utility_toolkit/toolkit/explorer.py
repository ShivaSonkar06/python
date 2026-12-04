"""Dynamic module exploration using dir()."""

import importlib


def explore_module(name):
    """
    Import a built-in or custom module by name and return dir(module).
    Short names of toolkit modules (e.g. 'file_ops') are accepted too.
    """
    name = name.strip()
    if not name:
        raise ValueError("Module name cannot be empty.")
    try:
        module = importlib.import_module(name)
    except ImportError:
        if "." in name:
            raise ValueError("Module '%s' could not be found." % name)
        try:
            module = importlib.import_module("toolkit." + name)
        except ImportError:
            raise ValueError("Module '%s' could not be found." % name)
    return dir(module)


if __name__ == "__main__":
    print(explore_module("math")[:10])
