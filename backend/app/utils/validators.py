import re

_EMAIL = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")
_USERNAME = re.compile(r"^[A-Za-z0-9_]{3,20}$")


def valid_username(value):
    return bool(value and _USERNAME.match(value))


def valid_email(value):
    return bool(value and _EMAIL.match(value))


def valid_password(value):
    return bool(value and len(value) >= 6)
