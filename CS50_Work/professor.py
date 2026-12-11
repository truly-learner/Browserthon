import random  # RNG module so we can generate random addition problems

def main():
    level = get_level()  # Lock in valid level 1, 2, or 3 — no sketchy inputs allowed
    score = 0  # Tracks how many problems you clutch up on out of 10

    for _ in range(10):  # Run 10 addition questions, pure grind
        x = generate_integer(level)  # First operand with exact digit count for the level
        y = generate_integer(level)  # Second operand — call once per number so RNG stays synced
        answer = x + y  # Real sum we're checking against
        attempts = 0  # Reset strikes for this specific question
        solved = False  # Tracks if you got it right within 3 tries

        while attempts < 3:  # Max 3 tries per problem before it calls you out
            try:
                guess = int(input(f"{x} + {y} = "))  # Ask for answer and cast to int
                if guess == answer:  # W — nailed it on this attempt
                    score += 1  # Add 1 to the score tally
                    solved = True  # Mark question cleared so we move on
                    break  # Exit the 3-try loop early
                raise ValueError  # Wrong number — trigger the same L path as bad input
            except ValueError:  # Either non-numeric input or wrong sum
                print("EEE")  # Classic Little Professor error flex
                attempts += 1  # Burn one of your 3 attempts

        if not solved:  # Burned all 3 tries and still didn't get it — major L
            print(f"{x} + {y} = {answer}")  # Show the answer and move to the next one

    print(f"Score: {score}")  # Final score out of 10


def get_level():
    while True:  # Keep asking until they give a valid level
        try:
            level = int(input("Level: "))  # Read level and convert to integer
            if level in [1, 2, 3]:  # Only 1, 2, or 3 pass the vibe check
                return level  # Return valid level and bounce out
            raise ValueError  # Out-of-range number (like -1 or 4) — throw ValueError
        except ValueError:  # Catches non-ints and invalid levels cleanly
            pass  # Loop back and reprompt "Level: "


def generate_integer(level):
    if level == 1:  # Level 1 = 1-digit non-negative integers (0 through 9)
        return random.randint(0, 9)  # Return a single random int in [0, 9]
    if level == 2:  # Level 2 = 2-digit integers (10 through 99, no leading zeros)
        return random.randint(10, 99)  # Return a single random int in [10, 99]
    if level == 3:  # Level 3 = 3-digit integers (100 through 999, no leading zeros)
        return random.randint(100, 999)  # Return a single random int in [100, 999]
    raise ValueError("Invalid level")  # Direct calls with bad levels get hit with ValueError


if __name__ == "__main__":
    main()  # Run the program when executed directly





    