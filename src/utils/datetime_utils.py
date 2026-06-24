"""
Date and Time Utilities.

Centralized datetime helper functions used
across the CEO Calendar Agent.

All internal application logic should use UTC.

Display layers may convert to local time zones.
"""

from datetime import (
    datetime,
    timezone,
)

from zoneinfo import (
    ZoneInfo,
)


# ==========================================================
# Current Time Helpers
# ==========================================================

def utc_now() -> datetime:
    """
    Return current UTC datetime.
    """

    return datetime.now(
        timezone.utc
    )


def local_now(
    timezone_name: str = "Asia/Kolkata",
    ) -> datetime:
    """
    Return current local datetime.

    Args:
        timezone_name:
            IANA timezone name.

    Example:
        Asia/Kolkata
        Asia/Dubai
    """

    return datetime.now(
        ZoneInfo(
            timezone_name
        )
    )


# ==========================================================
# Parsing Helpers
# ==========================================================

def parse_graph_datetime(
    value: str,
    ) -> datetime:
    """
    Parse Microsoft Graph datetime string.

    Graph typically returns:

    2026-06-20T05:30:00.0000000

    Returns:
        UTC-aware datetime.
    """

    if not value:
        raise ValueError(
            "Datetime value cannot be empty."
        )

    dt = datetime.fromisoformat(
        value
    )

    return dt.replace(
        tzinfo=timezone.utc
    )


def parse_iso_datetime(
    value: str,
    ) -> datetime:
    """
    Parse ISO datetime string.

    Supports:
        2026-06-20T05:30:00Z
        2026-06-20T05:30:00+00:00
    """

    if value.endswith("Z"):
        value = value.replace(
            "Z",
            "+00:00"
        )

    return datetime.fromisoformat(
        value
    )


# ==========================================================
# Conversion Helpers
# ==========================================================

def convert_timezone(
    dt: datetime,
    timezone_name: str,
    ) -> datetime:
    """
    Convert datetime to target timezone.

    Example:
        UTC -> Asia/Kolkata
        UTC -> Asia/Dubai
    """

    return dt.astimezone(
        ZoneInfo(
            timezone_name
        )
    )


def to_ist(
    dt: datetime,
    ) -> datetime:
    """
    Convert UTC datetime to IST.
    """

    return convert_timezone(
        dt,
        "Asia/Kolkata"
    )


def to_uae(
    dt: datetime,
    ) -> datetime:
    """
    Convert UTC datetime to UAE time.
    """

    return convert_timezone(
        dt,
        "Asia/Dubai"
    )


# ==========================================================
# Formatting Helpers
# ==========================================================

def format_datetime(
    dt: datetime,
    fmt: str = "%d-%b-%Y %I:%M %p",
    ) -> str:
    """
    Format datetime for display.

    Example:
        20-Jun-2026 11:00 AM
    """

    return dt.strftime(
        fmt
    )


# ==========================================================
# Date Range Helpers
# ==========================================================

def start_of_day_utc(
    dt: datetime,
    ) -> datetime:
    """
    Return UTC start of day.
    """

    return dt.replace(
        hour=0,
        minute=0,
        second=0,
        microsecond=0,
    )


def end_of_day_utc(
    dt: datetime,
    ) -> datetime:
    """
    Return UTC end of day.
    """

    return dt.replace(
        hour=23,
        minute=59,
        second=59,
        microsecond=999999,
    )


# ==========================================================
# Comparison Helpers
# ==========================================================

def is_past(
    dt: datetime,
    ) -> bool:
    """
    Check if datetime is in the past.
    """

    return dt < utc_now()


def is_future(
    dt: datetime,
    ) -> bool:
    """
    Check if datetime is in the future.
    """

    return dt > utc_now()