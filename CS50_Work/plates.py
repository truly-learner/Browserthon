def main():
    plate = input("Plate: ") # Must be string !
    if is_valid(plate):
        print("Valid") # Once hit_number becomes True, any letter that comes after a number ("CS50P") triggers the return False
    else:
        print("Invalid") # The first no. (not hit_number) cannot be "0" ("CS05" fails, while "CS50" and "HELLO0" pass)


def is_valid(s):
    if len(s) < 2 or len(s) > 6: # len(s) < 2 or len(s) > 6 rejects "H" (too short) and "OUTATIME" (too long)
        return False

    spot = 0
    hit_number= False


    for ch in s:
        spot += 1 # since there is no spot++ increment operator like in  C/C++ ......

        if not ch.isalnum(): # .isalnum() is OP method which allows letters and numbers only - so "PI3.14" and "HELLO, WORLD" get rejected right away
            return False

        if spot <= 2: # spot counts which character youre on (1, 2, 3...), and .isalpha() checks that spots 1 and 2 are letters
            if not ch.isalpha():
                return False
        else:
            if ch.isdigit():
                if not hit_number and ch == "0": # ch is a string like "0", not the number 0
                    return False
                hit_number =True
            else:
                if hit_number:
                    return False

    return True


if __name__ == "__main__":
    main()