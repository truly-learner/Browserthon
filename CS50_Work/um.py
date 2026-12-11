import re
import sys


def main():
    if len(sys.argv) > 1:
        raw_text = " ".join(sys.argv[1:])
    else:
        raw_text = input("Text: ")
    print(count(raw_text))


def count(s):
    if not isinstance(s, str):
        return 0

    matches = re.findall(r"\bum\b", s, re.IGNORECASE)
    return len(matches)


if __name__ == "__main__":
    main()