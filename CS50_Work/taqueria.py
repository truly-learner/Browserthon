MenuDict = {
    "Baja Taco": 4.25,
    "Burrito": 7.50,
    "Bowl": 8.50,
    "Nachos": 11.00,
    "Quesadilla": 8.50,
    "Super Burrito": 8.50,
    "Super Quesadilla": 9.50,
    "Taco": 3.00,
    "Tortilla Salad": 8.00
}


def main():
    total = 0.0

    while True:
        try:
            answer = input("Item: ").strip().title() # Proff. taught .title() in previous weeks!
        except EOFError: # looked up in internet i wasnt able to catch that "end of input" signal but i got to know you can cleanly break out of the while True: loop and exit back to your terminal prompt
            print() # breaks the code / stops
            break

        if answer in MenuDict:
            total = total + MenuDict[answer]
            print(f"Total: ${total:.2f}")


if __name__ == "__main__":
    main()

