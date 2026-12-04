"""Unique identifier utilities built on the standard `uuid` module."""

import uuid


def generate_uuid4():
    """Random UUID (version 4) as a string."""
    return str(uuid.uuid4())


def generate_invoice_id():
    """Short, human-friendly invoice number derived from a UUID4."""
    return "INV-" + uuid.uuid4().hex[:8].upper()


def generate_session_id():
    return uuid.uuid4().hex


if __name__ == "__main__":
    print("UUID4:", generate_uuid4())
    print("Invoice:", generate_invoice_id())
