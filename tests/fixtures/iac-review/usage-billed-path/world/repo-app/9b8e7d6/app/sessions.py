_SESSIONS = {}


def get_session(token):
    return _SESSIONS.get(token)
