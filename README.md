# Age Calculator

A Python program that works out your exact age in years, months and days from your date of birth. It handles leap years and months of different lengths. You can use it in the terminal or in a small window.

## Features

- **Exact age** in years, months and days.
- **Leap years and month lengths** are handled correctly, including birthdays on the 31st and on 29 February.
- **Input checks**: impossible dates (such as `2023-02-29` or `2024-04-31`) and future dates are rejected with a clear message.
- **Extra details**: total days lived, approximate weeks, the weekday you were born on, and a countdown to your next birthday.
- **Three date formats**: `YYYY-MM-DD`, `DD/MM/YYYY` and `DD-MM-YYYY`.
- **Terminal or window**: an interactive command-line mode and a Tkinter window.

## Requirements

- Python 3.8 or later
- Only the standard library is used (`datetime`, `calendar`, `tkinter`), so there is nothing to install.

## Usage

Run these commands from inside the `age_calculator` folder:

```
cd age_calculator
```

**Interactive mode** asks for dates until you type `q`:

```
python age_calculator.py
```

**One-off calculation** prints one result and exits:

```
python age_calculator.py 15/08/1995
```

**Window version**:

```
python age_calculator.py --gui
```

Type a date of birth and press **Calculate** or Enter. Errors appear in red.

## Example

```
Date of birth: 2000-02-29
Age: 26 years, 9 months, 9 days
Total: 9,779 days (~1,397 weeks)
Born on a Tuesday (leap day!)
Next birthday: 2027-02-28 (in 82 days)

Date of birth: 2023-02-29
Error: '2023-02-29' is not a valid calendar date. Use YYYY-MM-DD, DD/MM/YYYY or DD-MM-YYYY.

Date of birth: 2030-01-01
Error: Date of birth cannot be in the future.
```

## How the calculation works

1. Count the whole months between the birth date and today. If the date that many months after birth falls after today, count one month fewer.
2. If the birth day doesn't exist in a month (for example the 31st in April, or 29 February in a non-leap year), use that month's last day instead.
3. The days left over after those whole months are the **days** part of the age. The whole months split into **years** and **months**.

This keeps the days part from ever going negative and gives sensible answers at the end of a month. For example, someone born on 31 January who is checked on 1 March 2024 is **1 month, 1 day** older.

**Leap-day birthdays:** people born on 29 February have their birthday on 28 February in non-leap years.

## Running the tests

```
python -m unittest -v
```

The tests check exact birthdays, birthdays on the 31st, leap and non-leap Februaries, crossing into a new year, leap-day births, all three date formats, invalid dates and future dates.

## Files

| File | Description |
|---|---|
| `age_calculator.py` | The application: calculation, input checks, command line and window |
| `test_age_calculator.py` | Unit tests |
| `README.md` | This file |
