# Main function is required in C, C++, and Java - but Python is chill language 👌
def main():
# Use tab key on keyboard!
    current_time = input("What time is it? ").strip()
    hours_float = convert(current_time)
# we need (tab) space cuz its just very important, wont cause trouble and interpreter dont get confused so yea.
    if 7.0 <= hours_float <= 8.0:
        print("breakfast time")
    elif 12.0 <= hours_float <= 13.0:
        print("lunch time")
    elif 18.0 <= hours_float <= 19.0:
        print("dinner time") # btw the number range in here is the numbers applicable, other than that, it just takes input and do nothing.

# Convert LHS and RHS of : in FLOAT number FORMAT from str
def convert(time): # Yo this time is acting like reference to current_time
    hours_str, minutes_str = time.split(":")
    hours = float(hours_str)
    minutes = float(minutes_str)
    return hours + (minutes / 60)

# I dont understand this but used the description's instruction given in the page
if __name__ == "__main__":
    main() # Idk why writing this much code ate my brain so much just getting dizzy 