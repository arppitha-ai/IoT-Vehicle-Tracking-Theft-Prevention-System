import pandas as pd
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer
)
from reportlab.lib.styles import getSampleStyleSheet

data = pd.read_csv("../data/location_history.csv")

pdf_file = "../reports/Vehicle_Report.pdf"

doc = SimpleDocTemplate(pdf_file)

styles = getSampleStyleSheet()

content = []

title = Paragraph(
    "IoT Vehicle Tracking & Theft Prevention Report",
    styles["Title"]
)

content.append(title)
content.append(Spacer(1, 20))

for _, row in data.iterrows():

    text = f"""
    Time: {row['Timestamp']}<br/>
    Latitude: {row['Latitude']}<br/>
    Longitude: {row['Longitude']}<br/>
    Status: {row['Status']}<br/>
    """

    content.append(
        Paragraph(text, styles["BodyText"])
    )

    content.append(Spacer(1, 10))

doc.build(content)

print("PDF Report Generated Successfully")
print("Saved to reports/Vehicle_Report.pdf")