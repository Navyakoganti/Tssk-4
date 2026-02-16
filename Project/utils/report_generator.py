from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from datetime import datetime

def generate_pdf_report(path, filename, category, summary, word_count, char_count):
    c = canvas.Canvas(path, pagesize=A4)
    width, height = A4

    y = height - 50
    c.setFont("Helvetica", 12)

    c.drawString(50, y, f"Document Name: {filename}")
    y -= 30
    c.drawString(50, y, f"Category: {category}")
    y -= 30
    c.drawString(50, y, f"Generated On: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    y -= 30
    c.drawString(50, y, f"Word Count: {word_count}")
    y -= 30
    c.drawString(50, y, f"Character Count: {char_count}")
    y -= 40

    c.drawString(50, y, "Summary:")
    y -= 20

    for line in summary.split("."):
        c.drawString(50, y, line.strip())
        y -= 20
        if y < 50:
            c.showPage()
            y = height - 50

    c.save()
