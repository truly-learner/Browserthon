import csv
import sys
from tabulate import tabulate


def main():
    if len(sys.argv) < 2:
        sys.exit("Too few command-line arguments")
    if len(sys.argv) > 2:
        sys.exit("Too many command-line arguments")

    nah = sys.argv[1]

    if not nah.endswith(".csv"):
        sys.exit("Not a CSV file")

    try:
        with open(nah, "r", newline="") as file:
            reader = csv.reader(file)
            rows = list(reader)
    except FileNotFoundError:
        sys.exit("File does not exist")

    if not rows:
        sys.exit("File is empty")

    headers = rows[0]
    table_data = rows[1:]

    print(tabulate(table_data, headers=headers, tablefmt="grid"))


if __name__ == "__main__":
    main()