#########################################################################################################################

#def main():
#    answer = showFuel("Fraction: ") # Proff. Malan's written code is stuck in my brain till my last breathe 
#    print(answer)

#def percentage(a,b): # why it looks easier to sort out problem in sub problems and then solve it 
#    return round((a/b)*100)

#def showFuel(prompt):
#    while True:
#        try:
#            fraction = input(prompt).strip()
#            strX, strY = fraction.split("/")
#            x = int(strX)
#            y = int(strY)
            
#            if x < 0 or y < 0 or x>y:
#                continue
                                                                        #OLD CODE 
#            percent = percentage(x,y)

#            if percent <=1:
#                return "E"
#            elif percent >= 99 : # damn even giving space between > and = throws error
#                return "F"
#            else:
#                return f"{percent}%"

#        except (ValueError, ZeroDivisionError):
#            pass

#if __name__ == "__main__":
#    main()

###############################################################################################################




def main():
    while True:
        try:
            pct = convert(input("Fraction: ").strip())
            print(gauge(pct))
            break
        except (ValueError, ZeroDivisionError):
            pass  # Bad input or zero denominator -> run it back


def convert(fraction):
    parts = fraction.split("/")  # Split into [numerator, denominator]
    if len(parts) != 2:
        raise ValueError  # Gotta be X/Y format, no cap

    x = int(parts[0].strip())  # Non-ints or floats blow up into ValueError
    y = int(parts[1].strip())

    if x < 0 or y < 0:
        raise ValueError  # Negative numbers take an L here

    if y == 0:
        raise ZeroDivisionError  # Check denominator == 0 BEFORE x > y so "1/0" raises ZeroDivisionError

    if x > y:
        raise ValueError  # Can't have more fuel than tank capacity

    return round((x / y) * 100)  # Return nearest int percentage (0..100)

def gauge(percentage):
    if percentage <= 1:
        return "E"
    if percentage >= 99:  # No space in >= — Python treats "> =" as a syntax error
        return "F"
    return f"{percentage}%"


if __name__ == "__main__":
    main()