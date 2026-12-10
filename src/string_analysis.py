"""String inspection and analysis helpers."""


def is_palindrome(text: str) -> bool:
    """Check whether alphanumeric characters in text form a palindrome."""
    normalized = "".join(ch.lower() for ch in text if ch.isalnum())
    return normalized == normalized[::-1]


def word_count(text: str) -> int:
    """Count whitespace-delimited words in text."""
    return len(text.split())
