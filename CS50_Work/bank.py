###########################################################################
#
#       #greeting = input("Greeting: ").strip().lower()
#
#        #if "hello" in greeting:
#        #    print("$0")
#        #elif greeting[0] == "h":                         #Old code btw 
#        #    print("$20")
#        #else:
#       #    print("$100")
#
############################################################################

def main():
    greeting = input("Greeting: ")  # Ask for the greeting IRL (in real life)
    print(f"${value(greeting)}")  # Only main() prints — value() just hands back the int


def value(greeting):
    clean = greeting.lower()  # Normalize case so "Hello", "HELLO", and "hello" all hit the same vibe

    if clean.startswith("hello"):  # Starts with "hello" - $0 payout, absolute W
        return 0
    if clean.startswith("h"):  # Starts with "h" (but not "hello") - $20 payout
        return 20
    return 100  # Anything else - $100 payout, tough luck


# Only run main() when executed directly, not when pytest imports value
if __name__ == "__main__":
    main()