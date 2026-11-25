# PyCalender

[![PyPI version](https://img.shields.io/pypi/v/pycalender)](https://pypi.org/project/pycalender/)
[![Python versions](https://img.shields.io/pypi/pyversions/pycalender)](https://pypi.org/project/pycalender/)
[![CI](https://github.com/Naitik944/100-Year-Calendar/actions/workflows/ci.yml/badge.svg)](https://github.com/Naitik944/100-Year-Calendar/actions/workflows/ci.yml)

PyCalender is a lightweight, dependency-free Python package for weekday
lookups, Gregorian leap-year detection, and calendar generation.

## Installation

```bash
python -m pip install pycalender
```

For development from a clone:

```bash
python -m pip install -e .
```

## Features

- Find the weekday for any valid date with `gdw()`.
- Detect Gregorian leap years with `is_leap_year()`.
- Generate a full-year or individual-month calendar with `get_calendar()`.
- No mandatory third-party runtime dependencies.
- Supports Python 3.10 and newer.

## Quick start

```python
import pycalender as pc

print(pc.gdw(2026, 11, 25))
print(pc.is_leap_year(2028))
print(pc.get_calendar(2026))
print(pc.get_calendar(2026, 11))
```

The first two calls produce:

```text
Wednesday
True
```

`get_calendar(2026)` returns a Monday-first calendar for the complete year.
`get_calendar(2026, 11)` returns a Monday-first calendar for November:

```text
   November 2026
Mo Tu We Th Fr Sa Su
                   1
 2  3  4  5  6  7  8
 9 10 11 12 13 14 15
16 17 18 19 20 21 22
23 24 25 26 27 28 29
30
```

## Public API

### `gdw(year: int, month: int, day: int) -> str`

Return the English weekday name for a valid Gregorian date. Invalid dates
raise `ValueError`; non-integer components raise `TypeError`.

### `is_leap_year(year: int) -> bool`

Return whether a year is a leap year in the Gregorian calendar. Years divisible
by 100 are not leap years unless they are also divisible by 400: 2000 is a leap
year, while 1900 is not. Supported years are 1 through 9999. A non-integer
raises `TypeError`; an out-of-range year raises `ValueError`.

### `get_calendar(year: int, month: int | None = None) -> str`

Return a calendar as a string, without printing. Omit `month` for the whole
year or specify a month from 1 through 12 for a single month. Calendars start
on Monday. Invalid types raise `TypeError`; out-of-range years or months raise
`ValueError`.

## Compatibility

PyCalender requires Python 3.10 or newer. The existing `gdw(year, month, day)`
API remains available from `pycalender` and retains its weekday-name result.
The package has no mandatory runtime dependencies.

## Development

Run the test suite:

```bash
python -m unittest discover -v
```

Build and validate release artifacts:

```bash
python -m pip install build twine
python -m build
python -m twine check dist/*
```

After reviewing the distributions, upload them manually with
`python -m twine upload dist/*`. Uploading a new release is required for PyPI
to display the updated package description.

## License

PyCalender is distributed under the MIT License. See [LICENSE](LICENSE).
