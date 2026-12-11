# Take Camel 'word' 
word = input("camelCase: ")
# produce its snake word!
print("snake_case: ", end="") # we dont want new line ✌️ for making it aesthetic

# Search for uppercase letter and then lowercase them! 
for letter in word: #for letter in word: automatically steps through word one character at a time—first character then the next then the next—until it hits the 
    if letter.isupper(): # to be honest saw internet to figure out how to check Capitalized letteer in between of word. - we use '.isupper()'
           print("_" + letter.lower(), end="") # Whenever there is a capital letter, we swap it for an underscore plus the lowercase version of that letter. 
    else:
        print(letter, end="") # If the letter is not capital, just leave it without giving a new line. 
print() # After all that, we are giving a new line. 