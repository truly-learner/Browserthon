import random  # RNG plug so the computer can pick a secret number out of thin air

def main():
    while True:  
        try:
            level = int(input("Level: "))  # Ask for the max number and force it to be an int
            if level > 0:  # Has to be positive (> 0), negative numbers are straight Ohio
                break  # Passed the vibe check, exit the level loop
        except ValueError:  # Bro typed "cat" instead of a number, absolute L
            pass  # Ignore the skill issue and loop back

    secret = random.randint(1, level)  # RNG cooks up the secret number between 1 and level

    while True:  # Main guessing arc — keeps spinning until they clutch up
        try:
            guess = int(input("Guess: "))  # Snatch their guess and convert to int
            if guess <= 0:  # Zero or negative guess? Straight negative aura, try again
                continue  # Skip the rest and re-prompt
        except ValueError:  # Typed straight gibberish again, bro is not cooking
            continue  # Run it back

        if guess < secret:  # Lowballed the number
            print("Too small!")  # Needs more power, aim higher
        elif guess > secret:  # Overshot it by a mile
            print("Too large!")  # Doing too much, dial it back
        else:  # Dead-on bullseye, W in the chat
            print("Just right!")  # Absolute cinema, they guessed it
            break  #GGs, peace out of the loop


# Standard Python gatekeeper so main() only runs when launched directly
if __name__ == "__main__":
    main()