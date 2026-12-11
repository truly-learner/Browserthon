import os
import sys
from PIL import Image, ImageOps

VALID_EXTS = {".jpg", ".jpeg", ".png"}


def main():
    # 1. Check command-line argument count (script name + input + output = 3)
    if len(sys.argv) < 3:
        sys.exit("Too few command-line arguments")
    if len(sys.argv) > 3:
        sys.exit("Too many command-line arguments")

    input_path = sys.argv[1]
    output_path = sys.argv[2]

    # 2. Extract extensions case-insensitively with os.path.splitext
    _, input_ext = os.path.splitext(input_path)
    _, output_ext = os.path.splitext(output_path)
    input_ext = input_ext.lower()
    output_ext = output_ext.lower()

    if input_ext not in VALID_EXTS:
        sys.exit("Invalid input")
    if output_ext not in VALID_EXTS:
        sys.exit("Invalid output")
    if input_ext != output_ext:
        sys.exit("Input and output have different extensions")

    # 3. Open input image & shirt overlay; exit cleanly if input is missing
    try:
        photo = Image.open(input_path)
    except FileNotFoundError:
        sys.exit("Input does not exist")

    shirt = Image.open("shirt.png")

    # 4. Resize and crop input to match shirt.png size, paste shirt with alpha mask, save
    fitted = ImageOps.fit(photo, shirt.size)
    fitted.paste(shirt, shirt)
    fitted.save(output_path)


if __name__ == "__main__":
    main()