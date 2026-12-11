import re # regular expression library


def main():
    print(validate(input("IPv4 Address: "))) # 


def validate(ip):
    if not isinstance(ip, str):
        return False

    octet = r"(?:0|[1-9][0-9]{0,2})"
    pattern = rf"^{octet}\.{octet}\.{octet}\.{octet}$" # honestly i used hints from google
    match = re.search(pattern, ip)
    if not match:
        return False

    return all(0 <= int(part) <= 255 for part in ip.split(".")) 


if __name__ == "__main__":
    main()