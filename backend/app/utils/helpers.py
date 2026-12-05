import random
import string


def generate_room_code(length=5):
    alphabet = "ABCDEFGHJKLMNPQRSTUVWXYZ23456789"  # no confusing 0/O/1/I
    return "".join(random.choices(alphabet, k=length))


def clamp(value, low, high):
    return max(low, min(high, value))
