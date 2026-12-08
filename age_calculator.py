"""
Age Calculator
--------------
Calculates exact age (years, months, days) from a date of birth.

Features
  * Handles leap years and variable month lengths (via calendar.monthrange).
  * Validates input: rejects malformed dates, impossible calendar dates
    (e.g. 2023-02-29, 2024-04-31) and dates in the future.
  * Interactive CLI (default) or a simple Tkinter GUI (--gui).

Usage
  python age_calculator.py              # interactive CLI
  python age_calculator.py 2000-02-29   # one-shot CLI
  python age_calculator.py --gui        # graphical interface
"""

from __future__ import annotations

import calendar
import sys
from datetime import date, datetime

DATE_FORMATS = ("%Y-%m-%d", "%d/%m/%Y", "%d-%m-%Y")
FORMAT_HINT = "YYYY-MM-DD, DD/MM/YYYY or DD-MM-YYYY"


class InvalidDateError(ValueError):
    """Raised when the user's input is not an acceptable date of birth."""


# --------------------------------------------------------------------------- #
# Core logic
# --------------------------------------------------------------------------- #
def parse_date(text: str) -> date:
    """Parse user text into a date, trying several common formats.

    datetime.strptime rejects impossible dates such as 2023-02-29 or
    2024-04-31, so calendar validity is enforced here.
    """
    text = text.strip()
    if not text:
        raise InvalidDateError("Please enter a date.")
    for fmt in DATE_FORMATS:
        try:
            return datetime.strptime(text, fmt).date()
        except ValueError:
            continue
    raise InvalidDateError(
        f"'{text}' is not a valid calendar date. Use {FORMAT_HINT}."
    )


def validate_birth_date(dob: date, today: date | None = None) -> None:
    today = today or date.today()
    if dob > today:
        raise InvalidDateError("Date of birth cannot be in the future.")


def calculate_age(dob: date, today: date | None = None) -> tuple[int, int, int]:
    """Return (years, months, days) between dob and today.

    Finds the largest number of whole months whose "monthiversary" does
    not pass `today`, then counts the remaining days. When the birth day
    doesn't exist in a month (e.g. the 31st, or 29 Feb in a non-leap
    year) it is clamped to that month's last day, so variable month
    lengths and leap years are always handled correctly.
    """
    today = today or date.today()
    validate_birth_date(dob, today)

    total_months = (today.year - dob.year) * 12 + (today.month - dob.month)
    if add_months(dob, total_months) > today:
        total_months -= 1

    days = (today - add_months(dob, total_months)).days
    years, months = divmod(total_months, 12)
    return years, months, days


def add_months(d: date, months: int) -> date:
    """Add months to a date, clamping the day to the target month's length."""
    y, m = divmod(d.month - 1 + months, 12)
    year, month = d.year + y, m + 1
    day = min(d.day, calendar.monthrange(year, month)[1])
    return date(year, month, day)


def next_birthday(dob: date, today: date | None = None) -> tuple[date, int]:
    """Return (date of next birthday, days until it).

    A 29 Feb birthday is celebrated on 28 Feb in non-leap years.
    """
    today = today or date.today()

    def birthday_in(year: int) -> date:
        if dob.month == 2 and dob.day == 29 and not calendar.isleap(year):
            return date(year, 2, 28)
        return date(year, dob.month, dob.day)

    nxt = birthday_in(today.year)
    if nxt < today:
        nxt = birthday_in(today.year + 1)
    return nxt, (nxt - today).days


def _plural(n: int, word: str) -> str:
    return f"{n} {word}{'' if n == 1 else 's'}"


def describe_age(dob: date, today: date | None = None) -> str:
    today = today or date.today()
    y, m, d = calculate_age(dob, today)
    total_days = (today - dob).days
    nxt, until = next_birthday(dob, today)

    lines = [
        f"Age: {_plural(y, 'year')}, {_plural(m, 'month')}, {_plural(d, 'day')}",
        f"Total: {total_days:,} days (~{total_days // 7:,} weeks)",
        f"Born on a {dob.strftime('%A')}"
        + (" (leap day!)" if (dob.month, dob.day) == (2, 29) else ""),
    ]
    if until == 0:
        lines.append("Happy birthday! 🎉")
    else:
        lines.append(f"Next birthday: {nxt.isoformat()} (in {_plural(until, 'day')})")
    return "\n".join(lines)


# --------------------------------------------------------------------------- #
# CLI
# --------------------------------------------------------------------------- #
def run_cli() -> None:
    print("=== Age Calculator ===")
    print(f"Enter your date of birth ({FORMAT_HINT}), or 'q' to quit.\n")
    while True:
        try:
            text = input("Date of birth: ")
        except (EOFError, KeyboardInterrupt):
            print("\nGoodbye!")
            return
        if text.strip().lower() in {"q", "quit", "exit"}:
            print("Goodbye!")
            return
        try:
            dob = parse_date(text)
            print(describe_age(dob))
        except InvalidDateError as exc:
            print(f"Error: {exc}")
        print()


# --------------------------------------------------------------------------- #
# GUI
# --------------------------------------------------------------------------- #
def run_gui() -> None:
    import tkinter as tk
    from tkinter import ttk

    root = tk.Tk()
    root.title("Age Calculator")
    root.resizable(False, False)

    frame = ttk.Frame(root, padding=16)
    frame.grid()

    ttk.Label(frame, text="Date of birth:").grid(row=0, column=0, sticky="w")
    entry = ttk.Entry(frame, width=18)
    entry.grid(row=0, column=1, padx=8)
    entry.focus()
    ttk.Label(frame, text=FORMAT_HINT, foreground="gray").grid(
        row=1, column=0, columnspan=3, sticky="w", pady=(2, 8)
    )

    result = tk.StringVar()
    result_label = ttk.Label(frame, textvariable=result, justify="left")
    result_label.grid(row=2, column=0, columnspan=3, sticky="w")

    def calculate(_event=None):
        try:
            result.set(describe_age(parse_date(entry.get())))
            result_label.configure(foreground="black")
        except InvalidDateError as exc:
            result.set(str(exc))
            result_label.configure(foreground="red")

    ttk.Button(frame, text="Calculate", command=calculate).grid(row=0, column=2)
    root.bind("<Return>", calculate)
    root.mainloop()


def main(argv: list[str]) -> int:
    if "--gui" in argv:
        run_gui()
    elif argv:
        try:
            print(describe_age(parse_date(argv[0])))
        except InvalidDateError as exc:
            print(f"Error: {exc}", file=sys.stderr)
            return 1
    else:
        run_cli()
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
