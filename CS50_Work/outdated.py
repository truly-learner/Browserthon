months = { # Calender
    "January": 1,
    "February": 2,
    "March": 3,
    "April": 4,
    "May": 5,
    "June": 6,
    "July": 7,
    "August": 8,
    "September": 9,
    "October": 10,
    "November": 11,
    "December": 12
}

while True:
    date = input("Date: ").strip()
    try:
        # Format 1: 9/8/1636
        a, b, c = date.split("/")
        a = int(a) # month
        b = int(b) # day
        c = int(c) # year
    except ValueError:
        try:
            # Format 2: September 8, 1636
            a, b, c = date.split(" ")
            if "," not in b:
                continue
            a = months[a.title()]
            b = int(b.replace(",", ""))
            c = int(c)
        except (ValueError, KeyError):
            continue

    if 1 <= a <= 12 and 1 <= b <= 31:
        print(f"{c}-{a:02}-{b:02}")
        break