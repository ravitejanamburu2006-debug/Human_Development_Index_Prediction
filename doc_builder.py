"""
doc_builder.py
---------------
Shared helper for building the phase-deliverable PDFs using ReportLab.
Provides a simple DocBuilder class with title pages, headings, paragraphs,
bullet lists, tables, and image embedding.
"""

from reportlab.lib.pagesizes import letter
from reportlab.lib.units import inch
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle,
    ListFlowable, ListItem, Image, PageBreak, HRFlowable
)

RED = colors.HexColor("#c0392b")
NAVY = colors.HexColor("#0a1230")
GREY = colors.HexColor("#555555")


class DocBuilder:
    def __init__(self, path, title, subtitle=None):
        self.path = path
        self.title = title
        self.subtitle = subtitle
        self.story = []
        self.styles = getSampleStyleSheet()

        self.styles.add(ParagraphStyle(
            name="DocTitle", fontSize=20, leading=24, textColor=RED,
            spaceAfter=6, fontName="Helvetica-Bold"))
        self.styles.add(ParagraphStyle(
            name="DocSubtitle", fontSize=11, leading=14, textColor=GREY,
            spaceAfter=18, fontName="Helvetica-Oblique"))
        self.styles.add(ParagraphStyle(
            name="H2", fontSize=14, leading=18, textColor=NAVY,
            spaceBefore=14, spaceAfter=8, fontName="Helvetica-Bold"))
        self.styles.add(ParagraphStyle(
            name="Body", fontSize=10, leading=15, spaceAfter=8,
            fontName="Helvetica"))
        self.styles.add(ParagraphStyle(
            name="BulletBody", fontSize=10, leading=14,
            fontName="Helvetica"))

        self._title_block()

    def _title_block(self):
        self.story.append(Paragraph(self.title, self.styles["DocTitle"]))
        if self.subtitle:
            self.story.append(Paragraph(self.subtitle, self.styles["DocSubtitle"]))
        self.story.append(HRFlowable(width="100%", color=RED, thickness=1.2))
        self.story.append(Spacer(1, 12))

    def heading(self, text):
        self.story.append(Paragraph(text, self.styles["H2"]))

    def para(self, text):
        self.story.append(Paragraph(text, self.styles["Body"]))

    def bullets(self, items):
        bl = ListFlowable(
            [ListItem(Paragraph(i, self.styles["BulletBody"]), bulletColor=RED)
             for i in items],
            bulletType="bullet", start="circle", leftIndent=16,
        )
        self.story.append(bl)
        self.story.append(Spacer(1, 8))

    def numbered(self, items):
        bl = ListFlowable(
            [ListItem(Paragraph(i, self.styles["BulletBody"]))
             for i in items],
            bulletType="1", leftIndent=16,
        )
        self.story.append(bl)
        self.story.append(Spacer(1, 8))

    def table(self, header, rows, col_widths=None):
        data = [header] + rows
        t = Table(data, colWidths=col_widths, repeatRows=1)
        t.setStyle(TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0), NAVY),
            ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
            ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
            ("FONTSIZE", (0, 0), (-1, -1), 8.5),
            ("GRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#cccccc")),
            ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#f5f5fa")]),
            ("VALIGN", (0, 0), (-1, -1), "TOP"),
            ("LEFTPADDING", (0, 0), (-1, -1), 6),
            ("RIGHTPADDING", (0, 0), (-1, -1), 6),
            ("TOPPADDING", (0, 0), (-1, -1), 5),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
        ]))
        self.story.append(t)
        self.story.append(Spacer(1, 10))

    def image(self, path, width=6.4 * inch, caption=None):
        try:
            img = Image(path, width=width, height=width * 0.62)
            self.story.append(img)
            if caption:
                self.story.append(Paragraph(
                    f"<i>{caption}</i>",
                    ParagraphStyle(name="Cap", fontSize=8.5, textColor=GREY,
                                   alignment=1, spaceBefore=4, spaceAfter=10)))
        except Exception as e:
            self.para(f"[Image could not be embedded: {e}]")

    def page_break(self):
        self.story.append(PageBreak())

    def spacer(self, h=10):
        self.story.append(Spacer(1, h))

    def build(self):
        doc = SimpleDocTemplate(
            self.path, pagesize=letter,
            topMargin=0.7 * inch, bottomMargin=0.7 * inch,
            leftMargin=0.75 * inch, rightMargin=0.75 * inch,
            title=self.title,
        )
        doc.build(self.story)
        print(f"Saved {self.path}")
