import csv
import sys


def main():
    # Check CLI args first — sys.argv[0] is the script name itself
    if len(sys.argv) < 3:
        sys.exit("Too few command-line arguments")
    if len(sys.argv) > 3:
        sys.exit("Too many command-line arguments")

    input_path = sys.argv[1]
    output_path = sys.argv[2]

    rows = []  # Collect cleaned student dicts before writing output CSV

    try:
        # DictReader automatically handles quoted fields like "Potter, Harry"
        with open(input_path, mode="r", newline="", encoding="utf-8") as infile:
            reader = csv.DictReader(infile)
            for row in reader:
                # Split "Last, First" into two clean parts and strip extra spaces
                last, first = [part.strip() for part in row["name"].split(",", 1)]
                rows.append({
                    "first": first,
                    "last": last,
                    "house": row["house"].strip(),
                })
    except OSError:
        # Missing file, permission issue, etc. -> exit cleanly with required message
        sys.exit(f"Could not read {input_path}")

    # Write new CSV with exact column order: first, last, house
    with open(output_path, mode="w", newline="", encoding="utf-8") as outfile: 
        fieldnames = ["first", "last", "house"]
        writer = csv.DictWriter(outfile, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


if __name__ == "__main__":
    main()