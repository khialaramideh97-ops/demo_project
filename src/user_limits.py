"""Small user-capacity example for the Git/CI classroom demo."""

MAX_USERS = 100


def has_capacity(current_users: int) -> bool:
    """Return whether at least one user slot remains."""
    return isinstance(current_users, int) and not isinstance(current_users, bool) and 0 <= current_users < MAX_USERS
