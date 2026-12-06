#!/usr/bin/env python3
"""countdown-to.py — count down to any date, live in the terminal.

Usage:
    ./countdown-to.py 2027-01-01            # New Year's Day
    ./countdown-to.py 2026-12-25 14:30      # Christmas, 2:30 pm
    ./countdown-to.py 2027-02-14 --once     # print once, don't tick

With no --once flag it ticks every second until the date arrives.
"""

import argparse
import sys
import time
from datetime import datetime

# Accepted input formats, most specific first.
FORMATS = ("%Y-%m-%d %H:%M", "%Y-%m-%d %H:%M:%S", "%Y-%m-%d")


def parse_target(text: str) -> datetime:
    """Parse a date string in one of the accepted formats."""
    for fmt in FORMATS:
        try:
            return datetime.strptime(text, fmt)
        except ValueError:
            continue
    raise ValueError(f"could not parse date: {text!r}")


def split_seconds(total: float) -> tuple[int, int, int, int]:
    """Split a duration in seconds into days, hours, minutes, seconds."""
    total = max(0, int(total))
    days, rem = divmod(total, 86400)
    hours, rem = divmod(rem, 3600)
    minutes, seconds = divmod(rem, 60)
    return days, hours, minutes, seconds


def describe(target: datetime, now: datetime) -> str:
    """One-line human-readable countdown for the given moment."""
    days, hours, minutes, seconds = split_seconds((target - now).total_seconds())
    label = target.strftime("%Y-%m-%d %H:%M")
    return f"{days}d {hours:02d}h {minutes:02d}m {seconds:02d}s until {label}"


def main() -> int:
    parser = argparse.ArgumentParser(description="Count down to a date.")
    parser.add_argument("date", help="target date, e.g. 2027-01-01 or 2026-12-25 14:30")
    parser.add_argument("--once", action="store_true",
                        help="print the countdown once instead of ticking")
    args = parser.parse_args()

    try:
        target = parse_target(args.date)
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        print("hint: use YYYY-MM-DD or YYYY-MM-DD HH:MM", file=sys.stderr)
        return 2

    if target <= datetime.now():
        print(f"That date has already passed: {target:%Y-%m-%d %H:%M}")
        return 1

    print(describe(target, datetime.now()))
    if args.once:
        return 0

    # Tick once per second, redrawing the same line, until we arrive.
    try:
        while True:
            time.sleep(1)
            now = datetime.now()
            if now >= target:
                print("\nTime's up! The moment has arrived.")
                return 0
            print(f"\r{describe(target, now)}", end="", flush=True)
    except KeyboardInterrupt:
        print("\nCountdown stopped.")
        return 0


if __name__ == "__main__":
    sys.exit(main())
