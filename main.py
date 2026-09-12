from datetime import date
#datetime module is used to work with dates and times in Python. It provides classes for manipulating dates and times in both simple and complex ways.

def get_day_of_week(year, month, day):
    """Return the day of the week for a given date."""
    return date(year, month, day).strftime("%A")


def main():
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
            print("-" * 40)

            again = input("\nCheck another date? (y/n): ").lower()

            if again != "y":
                print("Thank you for using the calendar!")
                break

        except ValueError:
            print("Invalid date or input. Please try again.")


if __name__ == "__main__":
    main()