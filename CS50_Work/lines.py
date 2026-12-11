import sys


def main():
    # Vibe check the CLI args before we let them cook
    if len(sys.argv) < 2:
        sys.exit("Too few command-line arguments")
    if len(sys.argv) > 2:
        sys.exit("Too many command-line arguments")

    filename = sys.argv[1]

    # Gatekeep anything that aint a .py file, lowkey sus otherwise
    if not filename.endswith(".py"): # Checked internet to find out this .endswith()
        sys.exit("Not a Python file")

    try:
        with open(filename, "r") as file:
            loc_count = 0

            for line in file:
                # Yeet leading whitespace to see what the line is actually giving
                stripped = line.lstrip()

                # Ghost blank lines (pure whitespace = zero aura)
                if stripped == "":
                    continue

                # Skip comments starting with #, no cap
                if stripped.startswith("#"):
                    continue

                # Docstrings and real code stay winning then count em up
                loc_count += 1

    except FileNotFoundError:
        # Bro tried to open a ghost file then L + ratio
        sys.exit("File does not exist")

    # Drop the final LOC count Ws at last finalllyy
    print(loc_count)


if __name__ == "__main__":
    main()