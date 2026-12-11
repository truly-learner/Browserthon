##############################################################################

#def isvowel(ch):
#    return ch.lower() in "aeiou"


#answer = input("Input: ")                              
                                                    # Previous CODE of twttr.py
#print("Output: ", end="")
#for letter in answer:
#    if not isvowel(letter):
#        print(letter, end="")
#print()

##############################################################################

def main():
    text = input("Input: ")  # Grab whatever the user typed in
    print(shorten(text))  # Only main() prints — shorten() just hands back the result, no cap


def shorten(word):
    vowels = "aeiouAEIOU"  # Lowercase + uppercase vowels both getting yeeted
    # Keep every char that isn't a vowel and stitch 'em back into a clean string
    return "".join(char for char in word if char not in vowels)


# Gatekeeper so main() only runs when executed directly, not when pytest imports shorten
if __name__ == "__main__":
    main()