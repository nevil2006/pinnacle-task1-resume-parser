from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from textwrap import wrap

def generate_pdf(r, filename="final_resume.pdf"):
    c = canvas.Canvas(filename, pagesize=A4)
    width, height = A4
    margin = 50
    y = height - 50
    max_chars = 95

    def center(text, size=12, bold=False):
        nonlocal y
        font = "Helvetica-Bold" if bold else "Helvetica"
        c.setFont(font, size)
        c.drawString((width - c.stringWidth(text, font, size)) / 2, y, text)
        y -= size + 6

    def section(title):
        nonlocal y
        y -= 12
        c.setFont("Helvetica-Bold", 11)
        c.drawString(margin, y, title.upper())
        y -= 4
        c.line(margin, y, width - margin, y)
        y -= 14

    def paragraph(text):
        nonlocal y
        c.setFont("Helvetica", 10)
        for line in wrap(text, max_chars):
            c.drawString(margin, y, line)
            y -= 14

    def bullet(text):
        nonlocal y
        c.setFont("Helvetica", 10)
        for line in wrap(text, max_chars - 4):
            c.drawString(margin + 12, y, "• " + line)
            y -= 14

    center(r["name"], 16, True)

    contact = f'{r["location"]} | {r["phone"]} | {r["email"]}'
    if r.get("linkedin"):
        contact += f' | LinkedIn'
    if r.get("github"):
        contact += f' | GitHub'

    center(contact, 10)
    y -= 10

    section("Professional Summary")
    paragraph(r["summary"])

    section("Skills")
    paragraph("Programming Languages: " + ", ".join(r["languages"]))
    paragraph("Core Areas: " + ", ".join(r["core_skills"]))
    paragraph("Tools & Frameworks: " + ", ".join(r["tools"]))

    section("Experience")
    for e in r["experience"]:
        bullet(e)

    section("Projects")
    for p in r["projects"]:
        bullet(p)

    section("Education")
    for ed in r["education"]:
        paragraph(ed)

    c.save()