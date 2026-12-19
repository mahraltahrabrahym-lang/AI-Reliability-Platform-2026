
from reportlab.lib.pagesizes import A4
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table
)
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib import colors


def generate_pdf_report(results, filename="AI_Report.pdf"):

    document = SimpleDocTemplate(
        filename,
        pagesize=A4
    )

    styles = getSampleStyleSheet()
    content = []

    content.append(
        Paragraph(
            "AI Reliability Evaluation Report",
            styles["Title"]
        )
    )

    content.append(Spacer(1, 20))

    content.append(
        Paragraph(
            "Evaluation Results",
            styles["Heading2"]
        )
    )

    table_data = [["Metric", "Result"]]

    for section, values in results.items():

        if isinstance(values, dict):
            for key, value in values.items():
                table_data.append([
                    str(key),
                    str(value)
                ])
        else:
            table_data.append([
                str(section),
                str(values)
            ])

    table = Table(table_data)

    table.setStyle([
        ("BACKGROUND", (0, 0), (-1, 0),
         colors.darkblue),
        ("TEXTCOLOR", (0, 0), (-1, 0),
         colors.white),
        ("GRID", (0, 0), (-1, -1), 0.5,
         colors.grey),
        ("PADDING", (0, 0), (-1, -1), 8)
    ])

    content.append(table)

    document.build(content)

    return filename
