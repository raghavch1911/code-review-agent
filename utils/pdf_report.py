from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas

def generate_pdf(text, filename="report.pdf"):
    c = canvas.Canvas(filename, pagesize=letter)

    width, height = letter
    y = height - 40

    c.setFont("Helvetica", 10)

    for line in text.split("\n"):
        if y < 40:
            c.showPage()
            c.setFont("Helvetica", 10)
            y = height - 40

        c.drawString(40, y, line[:110])
        y -= 15

    c.save()

    return filename