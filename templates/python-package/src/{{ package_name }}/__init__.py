"""Greeting library used by the generated project's CI."""

__all__ = ["greet"]


def greet(name: str = "world") -> str:
    """Return a greeting for the given name."""
    return f"hello {name}"
