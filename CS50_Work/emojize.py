import emoji # not going to lie I checked internet for this to happen.


def main():
    text = input("Input: ")# internet used: for language = "alias"
    converted = emoji.emojize(text, language="alias") #Standard emoji.emojize(text) only recognizes official CLDR names, which can miss common aliases like :smile_cat: or :thumbs_up:
    print(f"Output: {converted}")


if __name__ == "__main__":
    main()