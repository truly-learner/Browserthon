import random  # Lets us pick a random item from a list
import sys  # Lets us read command-line arguments (sys.argv) and exit the program (sys.exit)
from pyfiglet import Figlet  # Imports the Figlet class to turn normal text into ASCII art


def main():
    figlet = Figlet()  # Creates a Figlet object that can render text in different ASCII fonts
    fonts = figlet.getFonts()  # Gets a list of all available font names

    # sys.argv[0] is always the script name ("figlet.py"), so length 1 means no extra arguments were typed
    if len(sys.argv) == 1:
        chosen_font = random.choice(fonts)  # Pick a random font since none was specified
    # Length 3 means script name + flag + font name (for example: python figlet.py -f slant)
    elif len(sys.argv) == 3 and sys.argv[1] in ["-f", "--font"]:
        font_name = sys.argv[2]  # Grab the font name the user passed in
        if font_name not in fonts:  # Check if that font actually exists
            sys.exit("Invalid usage")  # Stop the program and print "Invalid usage"
        chosen_font = font_name  # Save the valid font name to use
    else:
        # Any other number or format of arguments is invalid, so quit with an error message
        sys.exit("Invalid usage")

    figlet.setFont(font=chosen_font)  # Tell Figlet which font style to use
    text = input("Input: ")  # Ask the user for the text they want to convert
    print("Output:")  # Print the label before the ASCII art
    print(figlet.renderText(text))  # Convert the text into ASCII art and print it


# Only run main() when this file is executed directly (not when imported by another file)
if __name__ == "__main__":
    main()