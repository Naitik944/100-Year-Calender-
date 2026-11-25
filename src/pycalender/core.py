"""Core date and calendar functions for PyCalender."""

import calendar
from datetime import date


def _validate_integer(value: int, name: str) -> None:
    if isinstance(value, bool) or not isinstance(value, int):
        raise TypeError(f"{name} must be an integer")


def _validate_year(year: int) -> None:
    _validate_integer(year, "year")
    if not 1 <= year <= 9999:
        raise ValueError("year must be between 1 and 9999")


def gdw(year: int, month: int, day: int) -> str:
    """Return the weekday name for a valid Gregorian date.

    Args:
        year: Year from 1 through 9999.
        month: Month from 1 through 12.
        day: A valid day in the specified month.

    Raises:
        TypeError: If a date component is not an integer.
        ValueError: If the date is invalid.
    """
    _validate_year(year)
    _validate_integer(month, "month")
    _validate_integer(day, "day")
    return date(year, month, day).strftime("%A")


def is_leap_year(year: int) -> bool:
    """Return whether *year* is a leap year in the Gregorian calendar.

    Args:
        year: Year from 1 through 9999.

    Raises:
        TypeError: If year is not an integer.
        ValueError: If year is outside the supported range.
    """
    _validate_year(year)
    return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)


def get_calendar(year: int, month: int | None = None) -> str:
    """Return a Monday-first calendar for a year or a specific month.

    Args:
        year: Year from 1 through 9999.
        month: Optional month from 1 through 12. If omitted, return the full
            year's calendar.

    Raises:
        TypeError: If year or month is not an integer.
        ValueError: If year or month is outside the supported range.
    """
    _validate_year(year)
    calendar_view = calendar.TextCalendar(firstweekday=calendar.MONDAY)

    if month is None:
        return calendar_view.formatyear(year)

    _validate_integer(month, "month")
    if not 1 <= month <= 12:
        raise ValueError("month must be between 1 and 12")

    return calendar_view.formatmonth(year, month)
