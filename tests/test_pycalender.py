import calendar
import unittest

import pycalender as pc


class TestGdw(unittest.TestCase):
    def test_weekday_for_normal_date(self):
        self.assertEqual(pc.gdw(2026, 11, 25), "Wednesday")

    def test_weekday_for_leap_day(self):
        self.assertEqual(pc.gdw(2024, 2, 29), "Thursday")

    def test_invalid_date_raises_value_error(self):
        with self.assertRaises(ValueError):
            pc.gdw(2023, 2, 29)

    def test_invalid_month_raises_value_error(self):
        with self.assertRaises(ValueError):
            pc.gdw(2024, 13, 1)

    def test_invalid_component_type_raises_type_error(self):
        with self.assertRaises(TypeError):
            pc.gdw(True, 1, 1)


class TestIsLeapYear(unittest.TestCase):
    def test_gregorian_leap_year_rules(self):
        expected = {
            2000: True,
            1900: False,
            2024: True,
            2025: False,
            2100: False,
        }
        for year, result in expected.items():
            with self.subTest(year=year):
                self.assertIs(pc.is_leap_year(year), result)

    def test_rejects_non_integer_year(self):
        for year in (True, 2024.0, "2024"):
            with self.subTest(year=year):
                with self.assertRaises(TypeError):
                    pc.is_leap_year(year)

    def test_rejects_out_of_range_year(self):
        for year in (0, 10000):
            with self.subTest(year=year):
                with self.assertRaises(ValueError):
                    pc.is_leap_year(year)


class TestGetCalendar(unittest.TestCase):
    def test_returns_full_year_calendar(self):
        result = pc.get_calendar(2026)
        expected = calendar.TextCalendar(calendar.MONDAY).formatyear(2026)
        self.assertEqual(result, expected)

    def test_returns_month_calendar(self):
        self.assertEqual(
            pc.get_calendar(2023, 1),
            "    January 2023\n"
            "Mo Tu We Th Fr Sa Su\n"
            "                   1\n"
            " 2  3  4  5  6  7  8\n"
            " 9 10 11 12 13 14 15\n"
            "16 17 18 19 20 21 22\n"
            "23 24 25 26 27 28 29\n"
            "30 31\n",
        )

    def test_month_calendar_is_returned_as_string(self):
        self.assertIsInstance(pc.get_calendar(2026, 11), str)

    def test_rejects_out_of_range_year(self):
        for year in (0, 10000):
            with self.subTest(year=year):
                with self.assertRaises(ValueError):
                    pc.get_calendar(year)

    def test_rejects_out_of_range_month(self):
        for month in (0, 13):
            with self.subTest(month=month):
                with self.assertRaises(ValueError):
                    pc.get_calendar(2026, month)

    def test_rejects_non_integer_month(self):
        for month in (True, 1.0, "1"):
            with self.subTest(month=month):
                with self.assertRaises(TypeError):
                    pc.get_calendar(2026, month)

    def test_rejects_non_integer_year(self):
        with self.assertRaises(TypeError):
            pc.get_calendar("2026")


if __name__ == "__main__":
    unittest.main()
