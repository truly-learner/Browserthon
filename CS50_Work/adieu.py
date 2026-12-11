import inflect  # External library so we dont gotta hardcode Oxford commas manually


def main():
    p = inflect.engine()  # Spawning the grammar engine, let him cook
    names = []  # Empty squad list to hold everyone we're saying peace out to

    while True:  # Infinite loop grind until the user hits Ctrl+D
        try:
            name = input("Name: ").strip()  # Snatch the name and trim the extra whitespace
        except EOFError:  # User hit Ctrl+ D — they ghosted the chat & time to dip
            print()  # Drop a clean newline so the terminal doesn't look crusty
            break  # Peace out of the loop

        if name:  # No empty strings allowed, keep it valid
            names.append(name)  # Add 'em to the roster

    if names:  # Only speak up if at least one person actually showed up
        joined = p.join(names)  # Automatically throws in commas and "and" — pure aura
        print(f"Adieu, adieu, to {joined}")  # Drop the final outro bar


# Classic Python boilerplate so main() only runs when we actually launch this file
if __name__ == "__main__":
    main()