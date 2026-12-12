"""Small helpers for the Bytown fleet tools."""

SEED = 15


def uptime_percent(up, total):
    """Return the percentage of devices that are up, rounded to 1 decimal. 0 devices gives 0.0."""
    if total <= 0:
        return 0.0
    return round(100 * up / total, 1)


def mgmt_port(index):
    """Return the management port of device number index: 9000 + SEED * 10 + index."""
    return 9000 + SEED * 10 + index
