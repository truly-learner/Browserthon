import re
import sys


def main():
    if len(sys.argv) > 1:
        raw_hours = " ".join(sys.argv[1:])
    else:
        raw_hours = input("Hours: ")
    print(convert(raw_hours))


def convert(s):
    if not isinstance(s, str):
        raise ValueError("Input must be a string")

    time_part = r"([0-9]{1,2})(?::([0-9]{2}))? (AM|PM)"
    pattern = rf"^{time_part} to {time_part}$"
    match = re.search(pattern, s)
    if not match:
        raise ValueError("Invalid time format")

    start_24 = to_24_hour(match.group(1), match.group(2), match.group(3))
    end_24 = to_24_hour(match.group(4), match.group(5), match.group(6))
    return f"{start_24} to {end_24}"


def to_24_hour(hour_str, minute_str, period):
    hour = int(hour_str)
    minute = int(minute_str) if minute_str is not None else 0

    # Valid 12-hour clock hours are 1 through 12; minutes are 0 through 59.
    if hour < 1 or hour > 12 or minute < 0 or minute > 59:
        raise ValueError("Hour or minute out of range")

    if period == "AM":
        hour24 = 0 if hour == 12 else hour
    else:  # period == "PM"
        hour24 = 12 if hour == 12 else hour + 12

    return f"{hour24:02}:{minute:02}"


if __name__ == "__main__":
    main()