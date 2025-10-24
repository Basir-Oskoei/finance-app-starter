import io
import pandas as pd
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas

def to_csv(trans_rows):
    df = pd.DataFrame(trans_rows)
    return df.to_csv(index=False).encode("utf-8")

def to_pdf(summary: dict, by_category: list, trend: list) -> bytes:
    buffer = io.BytesIO()
    c = canvas.Canvas(buffer, pagesize=A4)
    width, height = A4
    y = height - 50
    c.setFont("Helvetica-Bold", 16)
    c.drawString(40, y, "Finance Report")
    y -= 30
    c.setFont("Helvetica", 12)
    c.drawString(40, y, f"Total income: {summary['total_income']:.2f}")
    y -= 18
    c.drawString(40, y, f"Total expense: {summary['total_expense']:.2f}")
    y -= 18
    c.drawString(40, y, f"Net: {summary['net']:.2f}")
    y -= 30
    c.setFont("Helvetica-Bold", 14); c.drawString(40, y, "By category")
    y -= 20; c.setFont("Helvetica", 12)
    for row in by_category[:20]:
        c.drawString(40, y, f"{row['category']}: {row['total']:.2f}")
        y -= 16
        if y < 80: c.showPage(); y = height - 50
    if y < 120: c.showPage(); y = height - 50
    c.setFont("Helvetica-Bold", 14); c.drawString(40, y, "Trend")
    y -= 20; c.setFont("Helvetica", 12)
    for row in trend[:30]:
        c.drawString(40, y, f"{row['period']}: income {row['income']:.2f}  expense {row['expense']:.2f}")
        y -= 16
        if y < 80: c.showPage(); y = height - 50
    c.save()
    return buffer.getvalue()
