import unittest
from datetime import date

from age_calculator import (
    InvalidDateError,
    calculate_age,
    next_birthday,
    parse_date,
)


class TestCalculateAge(unittest.TestCase):
    def test_exact_birthday(self):
        self.assertEqual(calculate_age(date(2000, 5, 15), date(2025, 5, 15)), (25, 0, 0))

    def test_day_before_birthday(self):
        self.assertEqual(calculate_age(date(2000, 5, 15), date(2025, 5, 14)), (24, 11, 29))

    def test_borrow_from_february_leap_year(self):
        # Feb 2024 has 29 days
        self.assertEqual(calculate_age(date(2000, 1, 31), date(2024, 3, 1)), (24, 1, 1))

    def test_borrow_from_february_non_leap_year(self):
        # Feb 2023 has 28 days
        self.assertEqual(calculate_age(date(2000, 1, 31), date(2023, 3, 1)), (23, 1, 1))

    def test_borrow_across_year_boundary(self):
        self.assertEqual(calculate_age(date(2000, 12, 20), date(2001, 1, 5)), (0, 0, 16))

    def test_leap_day_birth(self):
        self.assertEqual(calculate_age(date(2000, 2, 29), date(2024, 2, 29)), (24, 0, 0))
        self.assertEqual(calculate_age(date(2000, 2, 29), date(2023, 3, 1)), (23, 0, 1))

    def test_born_today(self):
        self.assertEqual(calculate_age(date(2025, 1, 1), date(2025, 1, 1)), (0, 0, 0))

    def test_future_date_rejected(self):
        with self.assertRaises(InvalidDateError):
            calculate_age(date(2030, 1, 1), date(2025, 1, 1))


class TestParseDate(unittest.TestCase):
    def test_formats(self):
        for text in ("2000-02-29", "29/02/2000", "29-02-2000"):
            self.assertEqual(parse_date(text), date(2000, 2, 29))

    def test_invalid_calendar_dates(self):
        for text in ("2023-02-29", "2024-04-31", "2024-13-01", "1900-02-29", "abc", ""):
            with self.assertRaises(InvalidDateError, msg=text):
                parse_date(text)


class TestNextBirthday(unittest.TestCase):
    def test_leap_day_in_non_leap_year(self):
        self.assertEqual(next_birthday(date(2000, 2, 29), date(2025, 1, 1)), (date(2025, 2, 28), 58))

    def test_birthday_today(self):
        self.assertEqual(next_birthday(date(2000, 6, 1), date(2025, 6, 1))[1], 0)


if __name__ == "__main__":
    unittest.main()
