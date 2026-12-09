def verify_session(header):
    """Return True when the Authorization header carries a valid session token."""
    if not header or not header.startswith("Bearer "):
        return False
    return _lookup(header.removeprefix("Bearer ")) is not None


def _lookup(token):
    from app.sessions import get_session

    return get_session(token)
