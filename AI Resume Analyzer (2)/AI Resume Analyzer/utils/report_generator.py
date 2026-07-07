import os
from datetime import datetime
from reportlab.lib import colors
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, ListFlowable, ListItem, PageBreak


def generate_pdf_report(candidate_name, ats_score, matched_skills, missing_skills, suggestions, report_dir, analysis_id=None):
    """Generate a polished PDF report for an analysis result."""
    os.makedirs(report_dir, exist_ok=True)
    report_name = f"report_{analysis_id if analysis_id is not None else datetime.now().strftime('%Y%m%d%H%M%S')}.pdf"
    report_path = os.path.join(report_dir, report_name)

    doc = SimpleDocTemplate(report_path, pagesize=letter, rightMargin=0.75 * inch, leftMargin=0.75 * inch, topMargin=0.75 * inch, bottomMargin=0.75 * inch)
    styles = getSampleStyleSheet()
    title_style = ParagraphStyle('TitleStyle', parent=styles['Heading1'], fontSize=20, textColor=colors.HexColor('#1f4e79'), spaceAfter=12)
    subtitle_style = ParagraphStyle('SubtitleStyle', parent=styles['Heading2'], fontSize=12, textColor=colors.HexColor('#4f4f4f'), spaceAfter=8)
    body_style = styles['BodyText']

    story = []
    story.append(Paragraph('AI Resume Analyzer Report', title_style))
    story.append(Paragraph(f'Candidate Name: {candidate_name}', subtitle_style))
    story.append(Paragraph(f'Date: {datetime.now().strftime("%d-%m-%Y")}', body_style))
    story.append(Spacer(1, 0.2 * inch))
    story.append(Paragraph(f'ATS Score: {ats_score}%', subtitle_style))
    story.append(Paragraph('Matched Skills:', subtitle_style))
    story.append(ListFlowable([ListItem(Paragraph(skill, body_style)) for skill in matched_skills], bulletType='bullet'))
    story.append(Spacer(1, 0.2 * inch))
    story.append(Paragraph('Missing Skills:', subtitle_style))
    story.append(ListFlowable([ListItem(Paragraph(skill, body_style)) for skill in missing_skills], bulletType='bullet'))
    story.append(Spacer(1, 0.2 * inch))
    story.append(Paragraph('Suggestions:', subtitle_style))
    story.append(ListFlowable([ListItem(Paragraph(suggestion, body_style)) for suggestion in suggestions], bulletType='bullet'))
    story.append(Spacer(1, 0.2 * inch))
    story.append(Paragraph('Prepared by AI Resume Analyzer', body_style))

    doc.build(story)
    return report_path
