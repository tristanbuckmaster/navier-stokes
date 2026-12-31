


class CheckFailed(Exception):
    pass


def require(condition, message):

    if not condition:
        raise CheckFailed(message)
