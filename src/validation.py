"""Lightweight input validation functions."""


def is_non_empty(value: str) -> bool:
    """Return True if value contains non-whitespace characters."""
    return isinstance(value, str) and bool(value.strip())


def is_valid_port(port: int) -> bool:
    """Return True if port is a valid TCP/UDP port number (1..65535)."""
    return isinstance(port, int) and not isinstance(port, bool) and 1 <= port <= 65535
