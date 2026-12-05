"""Small timeout configuration example for the Git/CI classroom demo."""

REQUEST_TIMEOUT = 20


def is_valid_timeout(value: object) -> bool:
    """Return whether timeout is an integer between 1 and 60 seconds."""
    return isinstance(value, int) and not isinstance(value, bool) and 1 <= value <= 60
