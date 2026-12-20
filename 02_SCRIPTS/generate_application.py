#!/usr/bin/env python3
"""Generate a one-page-oriented ATS-safe resume and traditional cover letter.

Usage:
    python generate_application.py --input application_data.json --outdir ./output

The Antigravity agent should create application_data.json from the JD + Evidence_Bank.md.
This script owns formatting; the agent owns truthful content selection.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any
from datetime import datetime

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_TAB_ALIGNMENT
from docx.enum.style import WD_STYLE_TYPE
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt


DEFAULT_CONTACT = {
    "name": "Thanmai Gudelli",
    "phone": "+1 (551) 376-8986",
    "email": "tgudelli@stevens.edu",
    "linkedin_text": "LinkedIn",
    "linkedin_url": "https://www.linkedin.com/in/thanmai-gudelli-a041a7347/",
    "github_text": "GitHub",
    "github_url": "https://github.com/thanmai-commits",
}


class ValidationError(Exception):
    pass


def sanitize_filename(value: str) -> str:
    value = re.sub(r"[^A-Za-z0-9._-]+", "_", value.strip())
    value = re.sub(r"_+", "_", value).strip("_")
    return value or "Application"


def words(text: str) -> int:
    return len(re.findall(r"\b\w+[\w+./#-]*\b", text or ""))


def set_font(run, size: float | None = None, bold: bool | None = None, name: str = "Calibri"):
    run.font.name = name
    if size is not None:
        run.font.size = Pt(size)
    if bold is not None:
        run.bold = bold
    rpr = run._r.get_or_add_rPr()
    rfonts = rpr.rFonts
    if rfonts is None:
        rfonts = OxmlElement("w:rFonts")
        rpr.insert(0, rfonts)
    for key in ("ascii", "hAnsi", "eastAsia", "cs"):
        rfonts.set(qn(f"w:{key}"), name)


def add_top_border(paragraph):
    ppr = paragraph._p.get_or_add_pPr()
    pbdr = OxmlElement("w:pBdr")
    top = OxmlElement("w:top")
    top.set(qn("w:val"), "single")
    top.set(qn("w:sz"), "10")
    top.set(qn("w:space"), "3")
    top.set(qn("w:color"), "000000")
    pbdr.append(top)
    ppr.append(pbdr)


def add_hyperlink(paragraph, text: str, url: str, size: float = 9.5):
    part = paragraph.part
    rid = part.relate_to(
        url,
        "http://schemas.openxmlformats.org/officeDocument/2006/relationships/hyperlink",
        is_external=True,
    )
    hyperlink = OxmlElement("w:hyperlink")
    hyperlink.set(qn("r:id"), rid)
    run = OxmlElement("w:r")
    rpr = OxmlElement("w:rPr")
    color = OxmlElement("w:color")
    color.set(qn("w:val"), "0000FF")
    underline = OxmlElement("w:u")
    underline.set(qn("w:val"), "single")
    sz = OxmlElement("w:sz")
    sz.set(qn("w:val"), str(int(size * 2)))
    szcs = OxmlElement("w:szCs")
    szcs.set(qn("w:val"), str(int(size * 2)))
    rpr.extend([color, underline, sz, szcs])
    run.append(rpr)
    t = OxmlElement("w:t")
    t.text = text
    run.append(t)
    hyperlink.append(run)
    paragraph._p.append(hyperlink)


def add_keep_together(paragraph):
    ppr = paragraph._p.get_or_add_pPr()
    keep = OxmlElement("w:keepLines")
    ppr.append(keep)


def validate_payload(data: dict[str, Any]):
    for key in ("company", "role", "resume", "cover_letter"):
        if key not in data:
            raise ValidationError(f"Missing required top-level field: {key}")

    resume = data["resume"]
    if not resume.get("summary"):
        raise ValidationError("resume.summary is required")
    if words(resume["summary"]) > 85:
        raise ValidationError("resume.summary exceeds 85 words; shorten it for one-page output")

    experiences = resume.get("experience", [])
    projects = resume.get("projects", [])
    if sum(len(x.get("bullets", [])) for x in experiences) > 8:
        raise ValidationError("Too many experience bullets (>8). Reduce for one-page output.")
    if len(projects) > 3:
        raise ValidationError("Too many projects (>3). Select only the most relevant projects.")
    if sum(len(x.get("bullets", [])) for x in projects) > 4:
        raise ValidationError("Too many project bullets (>4). Reduce for one-page output.")

    for group_name in ("experience", "projects", "research"):
        for item in resume.get(group_name, []):
            for bullet in item.get("bullets", []):
                if words(bullet) > 38:
                    raise ValidationError(
                        f"A {group_name} bullet exceeds 38 words: {bullet[:80]}..."
                    )

    cl = data["cover_letter"]
    paragraphs = cl.get("paragraphs", [])
    if not 3 <= len(paragraphs) <= 5:
        raise ValidationError("cover_letter.paragraphs must contain 3-5 paragraphs")
    total = sum(words(p) for p in paragraphs)
    if total > 460:
        raise ValidationError(f"Cover letter is too long ({total} words > 460)")


def configure_resume_styles(doc: Document):
    normal = doc.styles["Normal"]
    normal.font.name = "Calibri"
    normal.font.size = Pt(9.8)
    normal.paragraph_format.space_before = Pt(0)
    normal.paragraph_format.space_after = Pt(0)
    normal.paragraph_format.line_spacing = 1.0

    h1 = doc.styles["Heading 1"]
    h1.font.name = "Calibri"
    h1.font.size = Pt(17.5)
    h1.font.bold = True
    h1.font.color.rgb = None
    h1.paragraph_format.space_before = Pt(0)
    h1.paragraph_format.space_after = Pt(0)

    h2 = doc.styles["Heading 2"]
    h2.font.name = "Calibri"
    h2.font.size = Pt(12)
    h2.font.bold = True
    h2.font.color.rgb = None
    h2.paragraph_format.space_before = Pt(3.2)
    h2.paragraph_format.space_after = Pt(0.8)
    h2.paragraph_format.keep_with_next = True

    if "Resume Bullet" not in doc.styles:
        bullet = doc.styles.add_style("Resume Bullet", WD_STYLE_TYPE.PARAGRAPH)
    else:
        bullet = doc.styles["Resume Bullet"]
    bullet.font.name = "Calibri"
    bullet.font.size = Pt(9.8)
    bullet.paragraph_format.left_indent = Inches(0.13)
    bullet.paragraph_format.first_line_indent = Inches(-0.09)
    bullet.paragraph_format.space_before = Pt(0)
    bullet.paragraph_format.space_after = Pt(0.35)
    bullet.paragraph_format.line_spacing = 1.0


def section_heading(doc: Document, text: str):
    p = doc.add_paragraph(text.upper(), style="Heading 2")
    add_top_border(p)
    return p


def role_line(doc: Document, left: str, date_text: str, page_width, left_margin, right_margin):
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(0.2)
    p.paragraph_format.keep_with_next = True
    usable = page_width - left_margin - right_margin
    p.paragraph_format.tab_stops.add_tab_stop(usable, WD_TAB_ALIGNMENT.RIGHT)
    r = p.add_run(left)
    set_font(r, size=9.8, bold=True)
    p.add_run("\t")
    r = p.add_run(date_text)
    set_font(r, size=9.8, bold=True)
    return p


def add_bullet(doc: Document, text: str):
    p = doc.add_paragraph(style="Resume Bullet")
    add_keep_together(p)
    r = p.add_run("• ")
    set_font(r, size=9.8)
    r = p.add_run(text.strip())
    set_font(r, size=9.8)
    return p


def add_label_line(doc: Document, label: str, value: str):
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(0.15)
    r = p.add_run(f"{label}: ")
    set_font(r, size=9.8, bold=True)
    r = p.add_run(value)
    set_font(r, size=9.8)
    return p


def build_resume(data: dict[str, Any], output: Path):
    resume = data["resume"]
    contact = {**DEFAULT_CONTACT, **data.get("contact", {})}

    doc = Document()
    sec = doc.sections[0]
    sec.top_margin = Inches(0.40)
    sec.bottom_margin = Inches(0.40)
    sec.left_margin = Inches(0.55)
    sec.right_margin = Inches(0.55)
    configure_resume_styles(doc)

    p = doc.add_paragraph(contact["name"], style="Heading 1")
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_after = Pt(0.6)
    r = p.add_run(f'{contact["phone"]} | {contact["email"]} | ')
    set_font(r, size=9.5)
    add_hyperlink(p, contact["linkedin_text"], contact["linkedin_url"], 9.5)
    r = p.add_run(" | ")
    set_font(r, size=9.5)
    add_hyperlink(p, contact["github_text"], contact["github_url"], 9.5)

    section_heading(doc, "Professional Summary")
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(0)
    r = p.add_run(resume["summary"].strip())
    set_font(r, size=9.8)

    if resume.get("education"):
        section_heading(doc, "Education")
        for ed in resume["education"]:
            left = " | ".join(x for x in [ed.get("degree"), ed.get("school"), ed.get("location")] if x)
            role_line(doc, left, ed.get("dates", ""), sec.page_width, sec.left_margin, sec.right_margin)
            details = ed.get("details", [])
            if details:
                p = doc.add_paragraph(" | ".join(details))
                p.paragraph_format.space_after = Pt(0.15)
                for r in p.runs:
                    set_font(r, size=9.8)

    if resume.get("skills"):
        section_heading(doc, "Technical Skills")
        for row in resume["skills"]:
            add_label_line(doc, row["label"], row["items"])

    if resume.get("experience"):
        section_heading(doc, "Professional Experience")
        for item in resume["experience"]:
            left = " | ".join(x for x in [item.get("title"), item.get("company"), item.get("location")] if x)
            role_line(doc, left, item.get("dates", ""), sec.page_width, sec.left_margin, sec.right_margin)
            for bullet in item.get("bullets", []):
                add_bullet(doc, bullet)

    if resume.get("projects"):
        section_heading(doc, "Projects")
        for item in resume["projects"]:
            tech = item.get("tech", "")
            left = item.get("name", "") + (f" | {tech}" if tech else "")
            role_line(doc, left, item.get("dates", ""), sec.page_width, sec.left_margin, sec.right_margin)
            for bullet in item.get("bullets", []):
                add_bullet(doc, bullet)

    if resume.get("research"):
        section_heading(doc, resume.get("research_heading", "Research"))
        for item in resume["research"]:
            left = " | ".join(x for x in [item.get("name"), item.get("organization")] if x)
            role_line(doc, left, item.get("dates", ""), sec.page_width, sec.left_margin, sec.right_margin)
            for bullet in item.get("bullets", []):
                add_bullet(doc, bullet)

    if resume.get("additional"):
        section_heading(doc, "Additional")
        p = doc.add_paragraph(" | ".join(resume["additional"]))
        for r in p.runs:
            set_font(r, size=9.8)

    for p in doc.paragraphs:
        ppr = p._p.get_or_add_pPr()
        widow = OxmlElement("w:widowControl")
        ppr.append(widow)

    doc.core_properties.title = f'{contact["name"]} - {data["company"]} - {data["role"]} Resume'
    doc.core_properties.subject = f'Tailored resume for {data["role"]} at {data["company"]}'
    doc.core_properties.author = contact["name"]
    doc.core_properties.keywords = ", ".join(data.get("keywords", []))
    doc.save(output)


def configure_cover_styles(doc: Document):
    normal = doc.styles["Normal"]
    normal.font.name = "Calibri"
    normal.font.size = Pt(11)
    normal.paragraph_format.space_after = Pt(8)
    normal.paragraph_format.line_spacing = 1.04


def build_cover_letter(data: dict[str, Any], output: Path):
    contact = {**DEFAULT_CONTACT, **data.get("contact", {})}
    cl = data["cover_letter"]
    doc = Document()
    sec = doc.sections[0]
    sec.top_margin = Inches(0.65)
    sec.bottom_margin = Inches(0.65)
    sec.left_margin = Inches(0.80)
    sec.right_margin = Inches(0.80)
    configure_cover_styles(doc)

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run(contact["name"])
    set_font(r, size=16, bold=True)

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_after = Pt(12)
    r = p.add_run(f'{contact["phone"]} | {contact["email"]} | ')
    set_font(r, size=10)
    add_hyperlink(p, contact["linkedin_text"], contact["linkedin_url"], 10)
    r = p.add_run(" | ")
    set_font(r, size=10)
    add_hyperlink(p, contact["github_text"], contact["github_url"], 10)

    p = doc.add_paragraph(cl.get("date", ""))
    p.paragraph_format.space_after = Pt(9)

    recipient = cl.get("recipient", {})
    for line in [recipient.get("name"), recipient.get("title"), recipient.get("organization"), *recipient.get("address_lines", [])]:
        if line:
            p = doc.add_paragraph(str(line))
            p.paragraph_format.space_after = Pt(0)

    salutation = cl.get("salutation") or "Dear Hiring Manager,"
    p = doc.add_paragraph(salutation)
    p.paragraph_format.space_before = Pt(9)
    p.paragraph_format.space_after = Pt(8)

    for text in cl.get("paragraphs", []):
        p = doc.add_paragraph(text.strip())
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT

    p = doc.add_paragraph("Sincerely,")
    p.paragraph_format.space_before = Pt(7)
    p.paragraph_format.space_after = Pt(0)
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(0)
    r = p.add_run(contact["name"])
    set_font(r, size=11, bold=True)

    doc.core_properties.title = f'{contact["name"]} - {data["company"]} - {data["role"]} Cover Letter'
    doc.core_properties.subject = f'Application for {data["role"]} at {data["company"]}'
    doc.core_properties.author = contact["name"]
    doc.save(output)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--input",
        required=True,
        help="Path to temporary application_data.json",
    )
    args = parser.parse_args()

    input_path = Path(args.input).expanduser().resolve()
    month_name = datetime.now().strftime("%B")

    base_dir = (
        Path.home()
        / "Desktop"
        / "Applications"
        / month_name
    )

    resume_dir = base_dir / "Resumes"
    cover_letter_dir = base_dir / "Cover_Letters"

    resume_dir.mkdir(parents=True, exist_ok=True)
    cover_letter_dir.mkdir(parents=True, exist_ok=True)

    try:
        data = json.loads(input_path.read_text(encoding="utf-8"))
        validate_payload(data)
    except (OSError, json.JSONDecodeError, ValidationError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2

    company = sanitize_filename(data["company"])
    role = sanitize_filename(data["role"])
    prefix = f"Thanmai_Gudelli_{company}_{role}"

    resume_out = resume_dir / f"{prefix}_Resume.docx"
    cover_out = cover_letter_dir / f"{prefix}_Cover_Letter.docx"

    build_resume(data, resume_out)
    build_cover_letter(data, cover_out)

    print(f"RESUME={resume_out}")
    print(f"COVER_LETTER={cover_out}")

    # Delete temporary structured-data file after successful generation.
    try:
        input_path.unlink()
    except OSError:
        pass

    return 0


if __name__ == "__main__":
    raise SystemExit(main())