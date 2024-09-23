from fpdf import FPDF

class ShirtificatePDF(FPDF):
    def header(self):
        self.set_font('Arial', 'B', 24)
        self.cell(0, 20, 'CS50 Shirtificate', align='C', ln=True)

    def add_shirt_image(self, image_path):
        self.image(image_path, x=0, y=60, w=self.w)

    def add_name_on_shirt(self, name):
        # Set font for name
        self.set_xy(0, 140)
        self.set_font('Arial', 'B', 30)
        self.set_text_color(255, 255, 255)
        self.cell(0, 10, name, align='C')

def main():
    name = input("Name: ")

    pdf = ShirtificatePDF(orientation='P', unit='mm', format='A4')
    pdf.add_page()

    pdf.add_shirt_image("shirtificate.png")
    pdf.add_name_on_shirt(name)

    pdf.output("shirtificate.pdf")

if __name__ == "__main__":
    main()
