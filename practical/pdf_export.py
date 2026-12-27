import sqlite3
from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet

# Connect to database
connection = sqlite3.connect("database/ledgernote.db")
cursor = connection.cursor()

cursor.execute("SELECT * FROM risks")
records = cursor.fetchall()

connection.close()

# Create PDF
pdf = SimpleDocTemplate("LedgerNote_Risk_Report.pdf", pagesize=A4)

styles = getSampleStyleSheet()
content = []

content.append(Paragraph(
    "LedgerNote Cybersecurity Risk Assessment Report",
    styles["Title"]
))

content.append(Spacer(1, 20))

content.append(Paragraph(
    "Risk Assessment Records",
    styles["Heading2"]
))

content.append(Spacer(1, 15))

data = [
    ["ID", "Risk Name", "Likelihood", "Impact",
     "Score", "Level", "Recommendation"]
]

for risk in records:
    data.append([
        str(risk[0]),
        str(risk[1]),
        str(risk[2]),
        str(risk[3]),
        str(risk[4]),
        str(risk[5]),
        str(risk[6])
    ])

table = Table(data, repeatRows=1)

table.setStyle([
    ("BACKGROUND", (0, 0), (-1, 0), colors.darkblue),
    ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
    ("GRID", (0, 0), (-1, -1), 1, colors.black),
    ("FONTSIZE", (0, 0), (-1, -1), 7),
    ("VALIGN", (0, 0), (-1, -1), "TOP"),
])

content.append(table)

pdf.build(content)

print("PDF Report Generated Successfully!")
print("File: LedgerNote_Risk_Report.pdf")