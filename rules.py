"""Scheduling rules and limits (Mitul)."""

TIME_SLOTS = [1, 2, 3, 4]


def fits_capacity(boat, load):
    return load <= boat["capacity"]




