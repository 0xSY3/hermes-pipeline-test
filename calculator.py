"""Tiny calculator module — fixture for the Zynd board-task pipeline e2e test."""


def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def greet(name):
    """Return a friendly greeting for ``name``."""
    if not isinstance(name, str):
        raise TypeError("name must be a string")
    return f"Hello, {name}!"
