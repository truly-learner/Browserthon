from pathlib import Path
from fpdf import FPDF


class Shirtificate(FPDF):
    def header(self):
        # Set up the top header—clean, bold, and centered
        self.set_font("Helvetica", "B", 32)
        self.set_text_color(0, 0, 0)
        self.set_y(25)
        self.cell(0, 15, "CS50 Shirtificate", align="C", new_x="LMARGIN", new_y="NEXT")
        self.ln(10)


def create_shirtificate(name, output_path="shirtificate.pdf", image_path=None):
    # Lowkey fallback so the script finds shirtificate.png no matter where it's run from
    if image_path is None:
        local_img = Path(__file__).resolve().parent / "shirtificate.png"
        image_path = str(local_img) if local_img.exists() else "shirtificate.png"

    # Spin up an A4 portrait PDF (210mm x 297mm) and lock it to one page so nothing spills over
    pdf = Shirtificate(orientation="P", unit="mm", format="A4")
    pdf.set_auto_page_break(auto=False, margin=0)
    pdf.add_page()

    # Center the shirt image horizontally on the 210mm-wide canvas
    img_width = 180
    x_pos = (210 - img_width) / 2
    y_pos = 60
    pdf.image(image_path, x=x_pos, y=y_pos, w=img_width)

    # Flex the users name in crisp white text right across the chest of the shirt
    pdf.set_font("Helvetica", "B", 22)
    pdf.set_text_color(255, 255, 255)
    pdf.set_y(y_pos + 55)
    pdf.cell(0, 12, f"{name} took CS50", align="C")

    # Export the final PDF
    pdf.output(output_path)


def main():
    # Grab the user's name and generate their shirtificate
    name = input("Name: ").strip()
    create_shirtificate(name)


if __name__ == "__main__":
    main()