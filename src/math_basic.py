"""Basic numeric utility functions."""


def clamp(value: float, minimum: float, maximum: float) -> float:
    """Clamp a numeric value between minimum and maximum bounds."""
    if minimum > maximum:
        raise ValueError("minimum cannot exceed maximum")
    return max(minimum, min(value, maximum))


def sign(value: float) -> int:
    """Return -1 for negative, 1 for positive, and 0 for zero."""
    if value > 0:
        return 1
    if value < 0:
        return -1
    return 0
