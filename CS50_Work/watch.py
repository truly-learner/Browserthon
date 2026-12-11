import re


def main():
    print(parse(input("HTML: ")))


def parse(s):
    if not isinstance(s, str):
        return None

    pattern = r'<iframe[^>]*\bsrc="https?://(?:www\.)?youtube\.com/embed/([A-Za-z0-9_-]+)"[^>]*></iframe>'  
    match = re.search(pattern, s)
    if not match:
        return None

    video_id = match.group(1)
    return f"https://youtu.be/{video_id}"


if __name__ == "__main__":
    main()