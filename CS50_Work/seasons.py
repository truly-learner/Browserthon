from datetime import date
import re
import sys
import inflect


p = inflect.engine()


def main():
    birth_str = input("Date of Birth: ").strip()
    birth_date = parse_date(birth_str)
    minutes = minutes_since(birth_date, date.today())
    print(format_minutes(minutes))


def parse_date(s):
    if not isinstance(s, str) or not re.fullmatch(r"\d{4}-\d{2}-\d{2}", s):
        sys.exit("Invalid date format")
    try:
        return date.fromisoformat(s)
    except ValueError:
        sys.exit("Invalid date")


def minutes_since(birth_date, today_date):
    if birth_date > today_date:
        sys.exit("Birthdate cannot be in the future")
    delta_days = (today_date - birth_date).days
    return round(delta_days * 24 * 60)


def format_minutes(minutes):
    words = p.number_to_words(minutes, andword="")
    return f"{words.capitalize()} minutes"


if __name__ == "__main__":
    main()