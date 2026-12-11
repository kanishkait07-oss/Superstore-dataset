"""Generate the final Superstore project report in PDF format."""

from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import (
    Image,
    KeepTogether,
    PageBreak,
    Paragraph,
    SimpleDocTemplate,
    Spacer,
    Table,
    TableStyle,
)


ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "reports" / "Superstore_Final_Project_Report.pdf"


def header_footer(canvas, document):
    """Draw page header and footer."""
    canvas.saveState()
    width, height = A4
    canvas.setFillColor(colors.HexColor("#17243d"))
    canvas.rect(0, height - 12 * mm, width, 12 * mm, fill=1, stroke=0)
    canvas.setFillColor(colors.white)
    canvas.setFont("Helvetica-Bold", 9)
    canvas.drawString(18 * mm, height - 8 * mm, "SUPERSTORE BUSINESS ANALYTICS")
    canvas.setFillColor(colors.HexColor("#7b8798"))
    canvas.setFont("Helvetica", 8)
    canvas.drawString(18 * mm, 10 * mm, "Final Project Report")
    canvas.drawRightString(width - 18 * mm, 10 * mm, f"Page {document.page}")
    canvas.restoreState()


def make_table(data, widths, header=True):
    """Create a consistently styled PDF table."""
    table = Table(data, colWidths=widths, repeatRows=1 if header else 0)
    style = [
        ("FONTNAME", (0, 0), (-1, -1), "Helvetica"),
        ("FONTSIZE", (0, 0), (-1, -1), 8),
        ("LEADING", (0, 0), (-1, -1), 10),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("GRID", (0, 0), (-1, -1), 0.25, colors.HexColor("#dce3ec")),
        ("LEFTPADDING", (0, 0), (-1, -1), 6),
        ("RIGHTPADDING", (0, 0), (-1, -1), 6),
        ("TOPPADDING", (0, 0), (-1, -1), 5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
    ]
    if header:
        style.extend([
            ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#2367d1")),
            ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
            ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
        ])
    for row in range(1, len(data)):
        if row % 2 == 0:
            style.append(
                ("BACKGROUND", (0, row), (-1, row), colors.HexColor("#f4f7fb"))
            )
    table.setStyle(TableStyle(style))
    return table


def bullet_list(items, styles):
    """Convert text items to paragraph bullets."""
    return [
        Paragraph(f"<bullet>&bull;</bullet>{item}", styles["BulletCustom"])
        for item in items
    ]


def generate_pdf():
    """Build and save the final project PDF."""
    styles = getSampleStyleSheet()
    styles.add(ParagraphStyle(
        name="TitleCustom",
        parent=styles["Title"],
        fontName="Helvetica-Bold",
        fontSize=28,
        leading=34,
        textColor=colors.HexColor("#17243d"),
        alignment=TA_CENTER,
        spaceAfter=12,
    ))
    styles.add(ParagraphStyle(
        name="SubtitleCustom",
        parent=styles["Normal"],
        fontSize=12,
        leading=18,
        textColor=colors.HexColor("#2367d1"),
        alignment=TA_CENTER,
        spaceAfter=8,
    ))
    styles.add(ParagraphStyle(
        name="SectionCustom",
        parent=styles["Heading1"],
        fontName="Helvetica-Bold",
        fontSize=16,
        leading=20,
        textColor=colors.HexColor("#17243d"),
        spaceBefore=10,
        spaceAfter=8,
    ))
    styles.add(ParagraphStyle(
        name="BulletCustom",
        parent=styles["BodyText"],
        fontName="Helvetica",
        fontSize=9,
        leading=13,
        leftIndent=12,
        firstLineIndent=-8,
        bulletIndent=0,
        spaceAfter=4,
    ))

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    document = SimpleDocTemplate(
        str(OUTPUT),
        pagesize=A4,
        rightMargin=18 * mm,
        leftMargin=18 * mm,
        topMargin=20 * mm,
        bottomMargin=16 * mm,
        title="Superstore Business Data Analytics and Dashboard - Final Report",
        author="Superstore Analytics Project",
    )

    story = []
    story.append(Spacer(1, 35 * mm))
    story.append(Paragraph("Superstore Business", styles["TitleCustom"]))
    story.append(Paragraph("Data Analytics and Dashboard", styles["TitleCustom"]))
    story.append(Spacer(1, 6 * mm))
    story.append(Paragraph(
        "FINAL PROJECT REPORT",
        styles["SubtitleCustom"],
    ))
    story.append(Spacer(1, 18 * mm))

    summary = [
        ["Verified KPI", "Result"],
        ["Total Sales", "$2,296,195.59"],
        ["Total Profit", "$286,241.42"],
        ["Profit Margin", "12.47%"],
        ["Total Quantity", "37,820"],
        ["Loss-Making Records", "18.73%"],
    ]
    story.append(make_table(summary, [90 * mm, 70 * mm]))
    story.append(Spacer(1, 12 * mm))
    story.append(Paragraph(
        "Pandas, Python, Flask, HTML, CSS, JavaScript, and Plotly",
        styles["SubtitleCustom"],
    ))
    story.append(PageBreak())

    story.append(Paragraph("1. Executive Overview", styles["SectionCustom"]))
    story.append(Paragraph(
        "The project delivers an end-to-end Superstore retail analytics solution, "
        "including data understanding, preprocessing, exploratory analysis, "
        "business KPIs, visualizations, a Flask REST API, and an interactive "
        "Plotly dashboard.",
        styles["BodyText"],
    ))
    story.append(Spacer(1, 4 * mm))

    story.append(Paragraph("Dataset Profile", styles["Heading2"]))
    dataset_table = [
        ["Metric", "Value"],
        ["Source rows", "9,994"],
        ["Clean rows", "9,977"],
        ["Duplicate rows removed", "17"],
        ["Source columns", "13"],
        ["Cleaned columns", "18"],
        ["Missing source values", "0"],
        ["Invalid discounts", "0"],
    ]
    story.append(make_table(dataset_table, [90 * mm, 70 * mm]))
    story.append(Spacer(1, 6 * mm))

    story.append(Paragraph("Executive KPIs", styles["Heading2"]))
    story.append(make_table(summary, [90 * mm, 70 * mm]))

    story.append(Paragraph("2. Key Business Findings", styles["SectionCustom"]))
    findings = [
        "West is the highest-sales region at $725,255.64.",
        "Consumer is the highest-sales segment at $1,160,832.77.",
        "Technology has the highest category profit; Furniture has the lowest.",
        "Tables has the lowest sub-category profit at $-17,725.48.",
        "Copiers has the highest sub-category profit.",
        "Texas is the lowest-profit state at $-25,750.98.",
        "Philadelphia is the lowest-profit city at $-13,843.21.",
        "18.73% of cleaned records have negative profit.",
        "Profit and Discount have a negative Pearson correlation of approximately -0.220.",
    ]
    story.extend(bullet_list(findings, styles))

    story.append(Paragraph("3. Category Performance", styles["SectionCustom"]))
    category_table = [
        ["Category", "Sales", "Profit", "Margin"],
        ["Technology", "$836,154.03", "$145,454.95", "17.40%"],
        ["Furniture", "$741,306.31", "$18,421.81", "2.49%"],
        ["Office Supplies", "$718,735.24", "$122,364.66", "17.02%"],
    ]
    story.append(make_table(category_table, [55 * mm, 35 * mm, 35 * mm, 35 * mm]))

    story.append(Paragraph("4. Profitability and Discount Analysis", styles["SectionCustom"]))
    discount_table = [
        ["Discount Band", "Sales", "Profit", "Margin"],
        ["0%", "$1,087,277.56", "$320,844.41", "29.51%"],
        ["1-20%", "$846,432.82", "$100,754.78", "11.90%"],
        ["21-30%", "$102,945.28", "$-10,357.22", "-10.06%"],
        ["31-40%", "$130,911.24", "$-25,448.19", "-19.44%"],
        ["41-50%", "$64,403.51", "$-22,999.54", "-35.71%"],
        ["Above 50%", "$64,225.17", "$-76,552.81", "-119.19%"],
    ]
    story.append(make_table(discount_table, [40 * mm, 40 * mm, 40 * mm, 40 * mm]))
    story.append(Spacer(1, 5 * mm))
    story.append(Paragraph(
        "<b>Interpretation:</b> Aggregate margins become negative in the 21-30% "
        "discount band and decline as discounts increase. This is a descriptive "
        "pricing signal and does not establish discount alone as the causal factor.",
        styles["BodyText"],
    ))

    story.append(Paragraph("Lowest-Profit States and Cities", styles["Heading2"]))
    geography_table = [
        ["State", "Profit", "City", "Profit"],
        ["Texas", "$-25,750.98", "Philadelphia", "$-13,843.21"],
        ["Ohio", "$-16,959.32", "Houston", "$-10,175.18"],
        ["Pennsylvania", "$-15,565.40", "San Antonio", "$-7,299.05"],
        ["Illinois", "$-12,601.65", "Lancaster", "$-7,239.07"],
    ]
    story.append(make_table(geography_table, [40 * mm, 40 * mm, 40 * mm, 40 * mm]))

    story.append(PageBreak())
    story.append(Paragraph("5. Project Deliverables", styles["SectionCustom"]))
    deliverables = [
        "Business requirements, problems, questions, scope, and stakeholder documentation.",
        "Raw and processed datasets with a documented data dictionary.",
        "Reusable Pandas cleaning and feature-engineering modules.",
        "EDA, KPI, business analysis, and visualization modules.",
        "Nine static Python visualizations with interpretation reporting.",
        "Flask REST API with health, KPI, aggregate, and dashboard endpoints.",
        "Responsive Plotly dashboard with filtering and error/loading states.",
        "Data-flow, connectivity, architecture, API, testing, and deployment documents.",
        "Automated test suite with 15 passing tests.",
    ]
    story.extend(bullet_list(deliverables, styles))

    story.append(Paragraph("6. Business Recommendations", styles["SectionCustom"]))
    recommendations = [
        "Set discount guardrails and require approval above 20%.",
        "Review Tables, Bookcases, Supplies, and Machines for pricing and cost exposure.",
        "Create recovery plans for Texas, Ohio, Pennsylvania, Illinois, and Colorado.",
        "Audit Philadelphia, Houston, San Antonio, Lancaster, Chicago, and Dallas.",
        "Protect Technology and Office Supplies while improving Furniture economics.",
        "Enrich the dataset with Order Date, Order ID, Customer ID, cost, and freight fields.",
    ]
    story.extend([
        Paragraph(f"<b>{index}. </b>{item}", styles["BulletCustom"])
        for index, item in enumerate(recommendations, 1)
    ])

    story.append(Paragraph("7. Known Limitations", styles["SectionCustom"]))
    limitations = [
        "Monthly and yearly trends cannot be calculated because Order Date is absent.",
        "Order count and average order value cannot be calculated because Order ID is absent.",
        "Customer contribution and repeat behavior cannot be calculated because Customer ID is absent.",
        "Contribution margin after freight and unit cost cannot be calculated because cost fields are absent.",
        "Observed correlations and aggregates are descriptive, not proof of causation.",
    ]
    story.extend(bullet_list(limitations, styles))

    story.append(Paragraph("8. Milestone Status", styles["SectionCustom"]))
    milestones = [["Milestone", "Status"]]
    names = [
        "Business Understanding",
        "Data Understanding",
        "Data Preprocessing",
        "Exploratory Data Analysis",
        "Business Analytics",
        "Data Visualization",
        "Backend Development",
        "Frontend Dashboard",
        "Backend/Frontend Connectivity",
        "Documentation",
        "Testing and Validation",
        "Final Reports",
    ]
    milestones.extend([[name, "Completed"] for name in names])
    story.append(make_table(milestones, [130 * mm, 30 * mm]))

    story.append(Paragraph("9. Future Enhancements", styles["SectionCustom"]))
    enhancements = [
        "Add order, customer, product, date, cost, and freight fields.",
        "Create monthly, yearly, cohort, and forecast models.",
        "Move to database-backed ingestion and scheduled refresh.",
        "Add authentication, role-based access, logging, and production deployment.",
        "Add automated CI/CD testing and dashboard export features.",
    ]
    story.extend(bullet_list(enhancements, styles))

    document.build(story, onFirstPage=header_footer, onLaterPages=header_footer)
    return OUTPUT


if __name__ == "__main__":
    output = generate_pdf()
    print(output)
