"""Interactive command-line interface for PyCalender."""

from pycalender import gdw, get_calendar as _get_calendar, is_leap_year


def get_day_of_week(year: int, month: int, day: int) -> str:
    """Return the day of the week for a given date."""
    return gdw(year, month, day)


def get_leap(year: int) -> bool:
    """Return True if the given year is a leap year, False otherwise."""
    return is_leap_year(year)


def get_calendar(year: int, month: int | None = None) -> str:
    """Return the calendar for a year or a specific month."""
    return _get_calendar(year, month)


def main() -> None:
    print("=" * 40)
    print("       100 YEAR CALENDAR")
    print("          2001 - 2100")
    print("=" * 40)

    while True:
        try:
            year = int(input("\nEnter year (2001-2100): "))

            if not 2001 <= year <= 2100:
                print("Please enter a year between 2001 and 2100.")
                continue

            month = int(input("Enter month (1-12): "))

            if not 1 <= month <= 12:
                print("Please enter a month between 1 and 12.")
                continue

            day = int(input("Enter day: "))

            # date() automatically checks whether the date is valid.
            result = get_day_of_week(year, month, day)

            print("\n" + "-" * 40)
            print(f"Date: {day:02d}/{month:02d}/{year}")
            print(f"Day : {result}")
            print(get_calendar(year, month))
            print(f"Leap year: {get_leap(year)}")
            print("-" * 40)

            again = input("\nCheck another date? (y/n): ").lower()

            if again != "y":
                print("Thank you for using the calendar!")
                break

        except ValueError:
            print("Invalid date or input. Please try again.")


if __name__ == "__main__":
    main()