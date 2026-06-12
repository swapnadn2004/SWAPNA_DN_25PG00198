from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet

def create_pdf(report_text):

    filename = "reports/generated_report.pdf"

    doc = SimpleDocTemplate(filename)

    styles = getSampleStyleSheet()

    story = []

    for line in report_text.split("\n"):

        if line.strip():

            story.append(
                Paragraph(line, styles["BodyText"])
            )

            story.append(
                Spacer(1, 8)
            )

    doc.build(story)

    return filename