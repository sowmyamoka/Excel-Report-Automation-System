import pandas as pd
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Image, Paragraph, Spacer
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet
import os

# Read new Excel file
df = pd.read_excel("studentsNew.xlsx")

# Add Serial Number
df.insert(0, "S.No", range(1, len(df) + 1))

pdf = SimpleDocTemplate("Student_Report_New.pdf")

styles = getSampleStyleSheet()

# Title
title = Paragraph("STUDENT DATABASE REPORT", styles['Heading1'])
subtitle = Paragraph("Including Elective Subjects", styles['Normal'])

elements = [title, Spacer(1,10), subtitle, Spacer(1,15)]

# Table header
data = [[
    "S.No", "Name", "Enrollment", "Gender", "Elective", "Phone", "Email", "Photo"
]]

# Add rows
for _, row in df.iterrows():
    img_path = row["Photo"]

    if os.path.exists(img_path):
        img = Image(img_path, width=40, height=40)
    else:
        img = Paragraph("No Img", styles['Normal'])

    data.append([
        row["S.No"],
        row["Name"],
        row["Enrollment"],
        row["Gender"],
        row["Elective"],
        row["Phone No."],
        row["Email"],
        img
    ])

# Create table
table = Table(data, repeatRows=1)

# Styling (different look)
table.setStyle(TableStyle([
    ('BACKGROUND', (0,0), (-1,0), colors.darkgreen),
    ('TEXTCOLOR', (0,0), (-1,0), colors.white),
    ('GRID', (0,0), (-1,-1), 0.5, colors.black),
    ('ALIGN', (0,0), (-1,-1), 'CENTER'),
]))

elements.append(table)

# Build PDF
pdf.build(elements)

print("✅ Student_Report_New.pdf created successfully!")