
from io import BytesIO
from xml.sax.saxutils import escape

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
    KeepTogether,
)


def safe(value):
    return escape(str(value or ""))


def create_assessment_pdf(result: dict) -> bytes:
    output = BytesIO()

    doc = SimpleDocTemplate(
        output,
        pagesize=A4,
        rightMargin=15 * mm,
        leftMargin=15 * mm,
        topMargin=15 * mm,
        bottomMargin=15 * mm,
    )

    styles = getSampleStyleSheet()

    styles.add(ParagraphStyle(
        name="Brand",
        parent=styles["Title"],
        alignment=TA_CENTER,
        textColor=colors.HexColor("#17324D"),
        spaceAfter=5,
    ))

    styles.add(ParagraphStyle(
        name="SmallText",
        parent=styles["Normal"],
        fontSize=8,
        leading=11,
        textColor=colors.HexColor("#586575"),
    ))

    story = [
        Paragraph("NeuroHire AI", styles["Brand"]),
        Paragraph(
            "Evidence-based candidate assessment report",
            styles["SmallText"]
        ),
        Spacer(1, 8 * mm),
    ]

    candidate = result.get("candidate_profile", {})
    job = result.get("job_profile", {})
    match = result.get("match_analysis", {})

    story += [
        Paragraph("1. Assessment Overview", styles["Heading1"]),
        Paragraph(safe(candidate.get("headline")), styles["Heading2"]),
        Paragraph(safe(candidate.get("summary")), styles["BodyText"]),
        Spacer(1, 3 * mm),
        Paragraph(
            f"<b>Evidence coverage:</b> "
            f"{result.get('match_score', 0):.1f}%",
            styles["Heading2"]
        ),
        Paragraph(
            "Weighted evidence coverage of supplied role requirements. "
            "This is not a hiring probability.",
            styles["SmallText"]
        ),
        Spacer(1, 5 * mm),
    ]

    story.append(Paragraph("2. Candidate Skills", styles["Heading1"]))

    skill_rows = [["Skill", "Source", "Evidence"]]

    for item in candidate.get("skills", []):
        skill_rows.append([
            Paragraph(safe(item.get("name")), styles["BodyText"]),
            Paragraph(safe(item.get("source")), styles["BodyText"]),
            Paragraph(safe(item.get("evidence")), styles["BodyText"]),
        ])

    if len(skill_rows) == 1:
        skill_rows.append(["No skills extracted", "", ""])

    skill_table = Table(
        skill_rows,
        colWidths=[40 * mm, 28 * mm, 120 * mm],
        repeatRows=1,
    )

    skill_table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#E8EEF4")),
        ("GRID", (0, 0), (-1, -1), 0.3, colors.grey),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("FONTSIZE", (0, 0), (-1, -1), 8),
        ("LEFTPADDING", (0, 0), (-1, -1), 5),
        ("RIGHTPADDING", (0, 0), (-1, -1), 5),
        ("TOPPADDING", (0, 0), (-1, -1), 5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
    ]))

    story += [skill_table, Spacer(1, 5 * mm)]

    story.append(
        Paragraph("3. Projects and Experience", styles["Heading1"])
    )

    for item in candidate.get("experience_evidence", []):
        story.append(KeepTogether([
            Paragraph(safe(item.get("title")), styles["Heading3"]),
            Paragraph(safe(item.get("evidence")), styles["BodyText"]),
            Spacer(1, 2 * mm),
        ]))

    story.append(
        Paragraph("4. Role Requirements", styles["Heading1"])
    )

    story.append(
        Paragraph(safe(job.get("role_title")), styles["Heading2"])
    )

    story.append(
        Paragraph(safe(job.get("role_summary")), styles["BodyText"])
    )

    rows = [["Requirement", "Importance", "Category", "Context"]]

    for item in job.get("requirements", []):
        rows.append([
            Paragraph(safe(item.get("name")), styles["BodyText"]),
            str(item.get("importance", "")),
            Paragraph(safe(item.get("category")), styles["BodyText"]),
            Paragraph(safe(item.get("context")), styles["BodyText"]),
        ])

    if len(rows) == 1:
        rows.append(["No requirements extracted", "", "", ""])

    table = Table(
        rows,
        colWidths=[43 * mm, 19 * mm, 35 * mm, 91 * mm],
        repeatRows=1,
    )

    table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#E8EEF4")),
        ("GRID", (0, 0), (-1, -1), 0.3, colors.grey),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("FONTSIZE", (0, 0), (-1, -1), 7),
        ("LEFTPADDING", (0, 0), (-1, -1), 4),
        ("RIGHTPADDING", (0, 0), (-1, -1), 4),
        ("TOPPADDING", (0, 0), (-1, -1), 4),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
    ]))

    story += [table, Spacer(1, 5 * mm)]

    story.append(
        Paragraph("5. Evidence Comparison", styles["Heading1"])
    )

    for key, label in [
        ("matched", "Matched with evidence"),
        ("partial", "Partially evidenced"),
        ("missing", "Not evidenced"),
    ]:
        story.append(Paragraph(label, styles["Heading2"]))

        items = match.get(key, [])

        if not items:
            story.append(Paragraph("None identified.", styles["BodyText"]))

        for item in items:
            block = [
                Paragraph(
                    safe(item.get("requirement")),
                    styles["Heading3"]
                ),
                Paragraph(
                    safe(item.get("assessment")),
                    styles["BodyText"]
                ),
            ]

            if item.get("candidate_evidence"):
                block.append(
                    Paragraph(
                        "<b>Evidence:</b> "
                        + safe(item["candidate_evidence"]),
                        styles["BodyText"]
                    )
                )

            if item.get("gap_or_next_step"):
                block.append(
                    Paragraph(
                        "<b>Next step:</b> "
                        + safe(item["gap_or_next_step"]),
                        styles["BodyText"]
                    )
                )

            story.append(KeepTogether(block))
            story.append(Spacer(1, 2 * mm))

    story.append(Paragraph("6. Strengths", styles["Heading1"]))

    for item in match.get("strengths", []):
        story.append(Paragraph("• " + safe(item), styles["BodyText"]))

    story.append(
        Paragraph("7. Development Recommendations", styles["Heading1"])
    )

    for item in result.get("recommendations", []):
        story.append(Paragraph("• " + safe(item), styles["BodyText"]))

    story.append(
        Paragraph("8. Public GitHub Intelligence", styles["Heading1"])
    )

    github_text = safe(
        result.get("github_info", "GitHub profile not provided.")
    ).replace("\n", "<br/>")

    story.append(Paragraph(github_text, styles["BodyText"]))

    story.append(
        Paragraph(
            "GitHub metadata is supplementary and does not prove "
            "authorship, proficiency or job performance.",
            styles["SmallText"]
        )
    )

    story.append(
        Paragraph("9. Technical Interview Kit", styles["Heading1"])
    )

    for index, question in enumerate(
        result.get("interview_questions", []), start=1
    ):
        block = [
            Paragraph(
                f"{index}. {safe(question.get('question'))}",
                styles["Heading3"]
            ),
            Paragraph(
                safe(question.get("topic"))
                + " | "
                + safe(question.get("difficulty"))
                + " | "
                + safe(question.get("question_type")),
                styles["SmallText"]
            ),
        ]

        for point in question.get("evaluation_points", []):
            block.append(
                Paragraph("• " + safe(point), styles["BodyText"])
            )

        if question.get("follow_up"):
            block.append(
                Paragraph(
                    "<b>Follow-up:</b> "
                    + safe(question["follow_up"]),
                    styles["BodyText"]
                )
            )

        story.append(KeepTogether(block))
        story.append(Spacer(1, 3 * mm))

    story += [
        Spacer(1, 5 * mm),
        Paragraph("Fairness and Limitations", styles["Heading2"]),
        Paragraph(
            "This report is an assistive evidence summary, not a hiring "
            "decision. Missing evidence does not establish lack of ability. "
            "Verify candidate claims directly and apply consistent, "
            "job-related criteria. Obtain appropriate consent before "
            "processing or distributing candidate documents.",
            styles["SmallText"]
        ),
    ]

    doc.build(story)

    return output.getvalue()
