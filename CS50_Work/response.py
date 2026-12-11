from validator_collection import checkers


def main():
    address = input("What's your email address? ")
    if is_valid_email(address):
        print("Valid")
    else:
        print("Invalid")


def is_valid_email(address):
    if not isinstance(address, str):
        return False
    return bool(checkers.is_email(address.strip()))


if __name__ == "__main__":
    main()